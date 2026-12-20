from random import sample,uniform

from time import monotonic

attractions={
 'highnoon':('🤠','Дикий Запад',2,'#ffc177','Первым нажмите на спуск после зелёного сигнала. При фальстарте вы пропускаете эту перестрелку. До трёх побед.'),
 'portraits':('🕵️','Угадай кто',2,'#d7c3ff','У каждого секретный портрет. Угадайте персонажа следующего игрока по кругу. Выбирайте вопросы о приметах и вычислите персонажа соперника. Ошибка при обвинении означает поражение.'),
 'citadel':('🏰','Осада замков',2,'#ffdb85','Укрепляйте стены, улучшайте шахту и отправляйте войска. Одновременные приказы, ограниченная казна и 12 дней до конца осады.'),
}

def _winner(values):
 return [i for i,v in enumerate(values) if v==max(values)]

class Arcade:
 def arcade_input(s,key,data,line):
  if key in s.done:return
  panel=s.panel(key)
  role=panel['action']
  pick=data.get('vote')
  if role=='trigger':
   if pick!=0:return
   elapsed=monotonic()-s.signal
   if elapsed<0 and s.size>2:
    s.done.add(key)
    if len(s.done)<s.size-1:return
    key=next(iter(s.active-s.done))
    s.moves[key]=None
   else:s.moves[key]=round(elapsed*1000)
   s.cue()
   return
  elif type(pick)!=int or not 0<=pick<len(panel.get('options',[])) or pick in panel.get('blocked',[]):return
  if panel.get('targets'):
   target=data.get('target',panel['targets'][0])
   if type(target)!=int or target not in panel['targets']:return 'Выберите соперника'
   pick=(pick,target)
  s.moves[key]=pick
  s.done.add(key)
  if s.done==s.active:s.cue()
 def _act(s,title,note,options=(),**board):
  return (yield from s._match('select',title,note,options=options,**board))
 def _cut(s,title,note='',delay=2.6,**board):
  yield from s.scene('reveal',title,note,seconds=delay,pause=True,names=list(map(s.nick,s.order)),**board)
 def _timed(s,act,title,note,**board):
  return (yield from s.scene(act,title,note,seconds=max(.01,s.alarm-monotonic()),timed=True,names=list(map(s.nick,s.order)),**board))
 def _join(s,role):
  yield from s._act('Готовы?',attractions[s.kind][4],['Я в игре'],private={k:dict(clue=role[i%len(role)]) for i,k in enumerate(s.order)})
 def highnoon(s):
  yield from s._join(['Стрелок '+str(i+1) for i in range(s.size)])
  tally=[0]*s.size
  for _ in range(max(9,3*s.size)):
   s.signal=monotonic()+uniform(2.4,6.3)
   s.alarm=s.signal+5
   pulled=yield from s._timed('trigger','Рука на спуске','Дождитесь зелёного сигнала!',bars=tally,cap=3)
   if not pulled:
    yield from s._cut('Слишком поздно','Никто не выстрелил',bars=tally,cap=3)
    continue
   shooter,ms=next(iter(pulled.items()))
   side=s.order.index(shooter) if ms is None or ms>=0 else 1-s.order.index(shooter)
   tally[side]+=1
   yield from s._cut('Очко · '+s.nick(s.order[side]),'Фальстарт соперника' if ms is None or ms<0 else f'Выстрел через {ms} мс',bars=tally,cap=3,strike=side)
   if max(tally)==3:break
  yield from s._podium(_winner(tally),'Счёт · '+' : '.join(map(str,tally)),bars=tally,cap=3)
 def live_arcade(s):
  role=s.stagecard['action']
  if role=='trigger':return dict(green=monotonic()>=s.signal)
  return {}
 def portraits(s):
  cast=sample(['Лев','Мира','Эмма','Даня','Даша','Лина','Стас','Соня','Ева','Макс','Тим','Лука','Кира','Зоя','Рома','Ян'],16)
  mysteries=sample(range(16),s.size)
  traits=['В шляпе?','В очках?','С усами?','Розовый фон?']
  traces=[[] for _ in s.order]
  guesses=[set(range(16)) for _ in s.order]
  available=[True]*s.size
  for turn in range(5*s.size):
   side=turn%s.size
   if not available[side]:continue
   player=s.order[side]
   suspect=mysteries[(side+1)%s.size]
   mask={k:dict(identity=mysteries[i],remaining=sorted(guesses[i]),trace=traces[i],seeking=s.nick(s.order[(i+1)%s.size])) for i,k in enumerate(s.order)}
   blocked=[i for i,_ in traces[side]]+[4+i for i in range(16) if i not in guesses[side]]
   action=yield from s._act('Ищет '+s.nick(player),'Спросите о примете или назовите персонажа. Ошибка — выбывание.',traits+cast,who=[player],private=mask,cast=cast,blocked=blocked)
   pick=action[player]
   if pick>=4:
    if pick-4==suspect:
     yield from s._podium(side,'Угадано · '+cast[suspect],cast=cast,answers=mysteries)
     return
    available[side]=False
    if sum(available)==1:
     yield from s._podium(available.index(True),'Последний в игре',cast=cast,answers=mysteries)
     return
    yield from s._cut('Не угадал · '+s.nick(player),'Выбор · '+cast[pick-4],cast=cast)
    continue
   yes=bool(suspect&(1<<pick))
   traces[side].append((pick,yes))
   guesses[side]={i for i in guesses[side] if bool(i&(1<<pick))==yes}
   yield from s._cut(traits[pick],'Да' if yes else 'Нет',delay=1.8,cast=cast)
 def citadel(s):
  fort=[100]*s.size
  cash=[6]*s.size
  income=[3]*s.size
  wall=[8]*s.size
  army=[0]*s.size
  names=['Шахта','Крепостная стена','Набор солдат','Штурм','Катапульта','Сбор дани']
  costs=[5,4,3,0,8,0]
  for day in range(1,13):
   private={k:dict(targets=s._opponents(fort,j),blocked=[i for i,c in enumerate(costs) if c>cash[j] or (i==3 and not army[j]) or (i==1 and wall[j]>=36)]) for j,k in enumerate(s.order)}
   plans=yield from s._act(f'День {day} / 12','Шахта +2 к доходу. Стена +18. Отряд +3 бойца. Штурм тратит армию, по 7 урона за бойца. Катапульта бьёт на 18. Дань +4.',[n+(f' · {c} 🪙' if c else '') for n,c in zip(names,costs)],private=private,who=s._survivors(fort),bars=fort,cap=100,treasury=cash,walls=wall,income=income,troops=army)
   damage=[0]*s.size
   for side,k in enumerate(s.order):
    if k not in plans:continue
    action,target=plans[k]
    cash[side]-=costs[action]
    if action==0:income[side]+=2
    if action==1:wall[side]=min(36,wall[side]+18)
    if action==2:army[side]+=3
    if action==3:damage[target]+=7*army[side];army[side]=0
    if action==4:damage[target]+=18
    if action==5:cash[side]+=4
    cash[side]+=income[side]
   contenders=[i for i,h in enumerate(fort) if h]
   for i,power in enumerate(damage):
    fort[i]=max(0,fort[i]-max(0,power-wall[i]))
    wall[i]=max(0,wall[i]-power)
   yield from s._cut('  •  '.join(names[plans[k][0]] for k in s.order if k in plans),'Урон по укреплениям · '+' / '.join(map(str,damage)),bars=fort,cap=100,walls=wall,losses=damage)
   if len(s._survivors(fort))<=1:break
  yield from s._podium(_winner(fort) if any(fort) else contenders,'Прочность замков',bars=fort,cap=100)
