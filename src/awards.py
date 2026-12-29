import os,sqlite3,json,sys,hashlib
from pathlib import Path
from collections import Counter


def _shelf(location):
 if location is None and not os.getenv('PARTY_TEST'):
  travelling=Path(sys.executable).parent/'Данные'
  folder=travelling if getattr(sys,'frozen',False) and travelling.is_dir() else Path(os.environ.get('LOCALAPPDATA',Path.home()))/'Shaloputy'
  folder.mkdir(exist_ok=True,parents=True)
  location=folder/'results.sqlite'
 db=sqlite3.connect(location or ':memory:',check_same_thread=False)
 db.execute('''CREATE TABLE IF NOT EXISTS podium (
 match TEXT, played TEXT DEFAULT CURRENT_TIMESTAMP, mode TEXT,
 alias TEXT, nickname TEXT, avatar INTEGER, score INTEGER, victory INTEGER,
 PRIMARY KEY(match,alias))''')
 db.execute('CREATE TABLE IF NOT EXISTS profiles(owner TEXT PRIMARY KEY, prior TEXT UNIQUE, display TEXT, icon INTEGER)')
 return db

def member(key):
 return 'browser:'+hashlib.sha256(key.encode()).hexdigest()

class Festival:
 def __init__(self,location=None):
  self.tally={};self.chart=[];self.saved=True;self.packs={};self.past=[]
  try:
   self.archive=_shelf(location)
   self.archive.execute('CREATE TABLE IF NOT EXISTS sets(tag TEXT PRIMARY KEY, cards TEXT)')
   self.packs={tag:json.loads(cards) for tag,cards in self.archive.execute('SELECT tag,cards FROM sets')}
   self._read()
  except (OSError,sqlite3.Error):self.saved=False
 def store_pack(self,tag,pack):
  self.packs[tag]=pack
  if self.saved:
   with self.archive:self.archive.execute('INSERT OR REPLACE INTO sets VALUES(?,?)',(tag,json.dumps(pack,ensure_ascii=False)))
 def identify(self,key,name,face,previous):
  if not self.saved:return
  owner=member(key)
  try:
   with self.archive:
    prior=None
    if previous:
     alias=previous.lower()
     if self.archive.execute('SELECT 1 FROM podium WHERE alias=? LIMIT 1',(alias,)).fetchone() and not self.archive.execute('SELECT 1 FROM profiles WHERE prior=?',(alias,)).fetchone():prior=alias
    self.archive.execute('INSERT INTO profiles VALUES(?,?,?,?) ON CONFLICT(owner) DO UPDATE SET display=excluded.display,icon=excluded.icon',(owner,prior,name,face))
   self._read()
  except sqlite3.Error:self.saved=False
 def _read(self):
  self.past=[dict(played=date,mode=game,names=names,high=score) for date,game,names,score in self.archive.execute(
   "SELECT datetime(played,'localtime'),mode,group_concat(CASE WHEN victory THEN nickname END,', '),max(score) FROM podium GROUP BY match ORDER BY max(rowid) DESC LIMIT 25")]
  self.chart=[dict(name=name,face=face,wins=wins,games=games) for name,face,wins,games,_ in self.archive.execute(
   '''SELECT coalesce(p.display,d.nickname),coalesce(p.icon,d.avatar),sum(d.victory),count(*),max(d.rowid)
   FROM podium d LEFT JOIN profiles p ON d.alias=p.owner OR d.alias=p.prior
   GROUP BY coalesce(p.owner,d.alias) HAVING sum(d.victory)>0
   ORDER BY sum(d.victory) DESC,count(*),max(d.rowid) DESC LIMIT 20''')]
 def start(self,seats):
  self.tally={k:Counter() for k in seats}
 def finish(self,table,seats):
  best=max(table.points.values())
  cards=[]
  for tag,title,unit in [
   ('salvo','🔥 Без промаха','попаданий подряд'),
   ('broadside','⚡ Быстрый залп','попаданий за 4 секунды или быстрее'),
   ('wrecks','⚓ Гроза морей','потоплено кораблей'),
   ('on_target','🎯 Меткий канонир','попаданий'),
   ('armadas','🌊 Адмирал','разгромлено флотов'),
   ('mask','🎭 Невидимка','успешных маскировок'),('sleuth','🔍 Сыщик','точных обвинений'),('rescue','🛟 Выручалочка','спасений'),('trick','🎭 Мастер блефа','игроков поверили'),('hits','⚡ Молниеносный ум','верных ответов'),('muse','🎯 Понятно без слов','раз угадали рисунки'),('bull','🤖 Лучший друг Кляксы','точных попаданий'),('fans','🌟 Хит вечера','голосов за одну работу'),('echo','🪞 Читает мысли','совпадений с исходным словом'),('art','🎨 Неутомимая кисть','рисунков'),('letters','✍️ Лев Толстой','символов в ответах'),('votes','🗳️ Голос народа','голосов отдано'),('early','🚀 На опережение','секунд оставалось при сдаче')]:
   record=max(c[tag] for c in self.tally.values())
   if record:
    stars=[seats[k]['name'] for k,c in self.tally.items() if c[tag]==record]
    cards.append(dict(title=title,names=' • '.join(stars),detail=f'{unit} · {record}'))
  if self.saved:
   try:
    with self.archive:
     self.archive.executemany('INSERT OR IGNORE INTO podium(match,mode,alias,nickname,avatar,score,victory) VALUES(?,?,?,?,?,?,?)',
      [(table.stamp,table.kind,member(k),p['name'],p['face'],table.points[k],int(best>0 and table.points[k]==best)) for k,p in seats.items()])
    self._read()
   except sqlite3.Error:self.saved=False
  return cards


