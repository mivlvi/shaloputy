import os,sys,shutil,tempfile
os.environ['PARTY_TEST']='yes'
from pathlib import Path
from songwords import fits,song_parts
import jukebox,party
for band,title,by,what in [
 ('Ed Sheeran','Shape of You','Эд Ширан|Эд Шеран|Ширан|Шеран|Sheeran|Эд Ширанн|Ed Sheeran','Шейп оф ю|Шэйп ов ю|Shape of you|Шейп оф юю'),
 ('Imagine Dragons','Believer','Имэджин Дрэгонс|Имеджин Драгонс','Беливер|Биливер'),
 ('The Weeknd','Blinding Lights','Уикенд|Уикнд|Зе Викенд','Блайндинг Лайтс'),
 ('Daft Punk','Get Lucky','Дафт Панк','Гет Лаки'),
 ('Mumiy Troll','Владивосток 2000','Мумий Тролль','Владивосток 2000'),
 ('Taylor Swift','Shake It Off','Свифт','Шейк ит оф'),
 ('Adele','Hello','Адель','Хеллоу'),
 ('Billie Eilish','Bad Guy','Билли Айлиш|Айлиш','Бэд гай|Бад гай')]:
 labels=song_parts(band+' — '+title)
 for field,items in [('singer',by),('song',what)]:
  for item in items.split('|'):assert fits(item,labels[field]),(item,labels[field])
  assert not any(fits(item,labels[field]) for item in ('а','Я не знаю','нет','Эд','123','zzzzz'))
assert list(song_parts('С днём рождения'))==['song']
print('Pronunciations passed')
party.urls=['http://127.0.0.1:8898']
client=party.app.test_client()
def post(action='',who='',**data):
 return client.post('/play',json=dict(host=party.master if not who else '',key=who,action=action,stamp=party.table.stamp,**data)).get_json()
people=['%032x'%n for n in range(3)]
for j,who in enumerate(people):post('join',who,name='Player'+str(j))
with tempfile.TemporaryDirectory() as work:
 jukebox.music_dir=Path(work)
 (jukebox.music_dir/'Ed Sheeran - Shape of You.wav').write_bytes(jukebox.synth('К Элизе'))
 conf=dict(party.room,mode='jukebox',flavours={'jukebox':jukebox.library})
 assert 'error' in post('start',room=conf)
 conf['songInput']=True
 post('start',room=conf)
 post('listen')
 a,b,c=people
 assert not 'Sheeran' in str(post('',a))
 assert post('submit',a,singer='Ширан')['musicStatus']==dict(singer=50)
 assert 'error' in post('submit',a,singer='Ширан',song='Oops')
 assert post('',a)['musicStatus']==dict(singer=50)
 assert post('submit',b,song='Шейп оф ю')['musicStatus']==dict(song=50)
 assert post('submit',b,singer='Эд Ширан')['musicStatus']['speed']<=50
 post('submit',b,singer='Эд Ширан')
 assert party.table.points[b]==150
 post('submit',a,passSong=True)
 assert party.table.points[a]==50
 party.table.deadline-=15
 assert post('submit',c,singer='Sheeran',song='Shape of You')['panel']['action']=='reveal'
 assert party.table.points[c]==125
 post('reset')
 conf['flavours']={}
 post('start',room=conf)
 assert not post('listen')['panel']['duet']
 post('submit',a,song=party.table.composition)
 assert party.table.points[a]==150
 print('Scoring, privacy, fallback passed')
