from random import choice,sample
from itertools import chain

from arcade import Arcade,attractions
duets=('fleet','gravity','cipher',*attractions)
tabletop=duets+("twins","loot","rise")
_keels=(4,3,3,2,2,2,1,1,1,1)

def _wake(hull):
 return {y*10+x for spot in hull for row,col in [divmod(spot,10)]
         for y in range(max(0,row-1),min(10,row+2))
         for x in range(max(0,col-1),min(10,col+2))}

_berths={span:[tuple(start+step*i for i in range(span)) for step in (1,10)
               for start in range(100) if start+step*(span-1)<100 and (step==10 or start%10+span<=10)]
         for span in set(_keels)}

def _launch():
 fleet=[]
 foam=set()
 for span in _keels:
  free=[strip for strip in _berths[span] if foam.isdisjoint(strip)]
  if not free:return _launch()
  strip=choice(free)
  fleet.append(strip)
  foam.update(_wake(strip))
 return fleet

def _legal(layout):
 if not isinstance(layout,list) or len(layout)!=10:return False
 foam=set()
 for span,strip in zip(_keels,layout):
  if not isinstance(strip,list) or len(strip)!=span or not all(type(cell)==int for cell in strip):return False
  if tuple(strip) not in _berths[span] or not foam.isdisjoint(strip):return False
  foam.update(_wake(strip))
 return True

def _radar(boats,fire,open_deck=False):
 chart=['water']*100
 for cell in fire:chart[cell]='miss'
 for boat in boats:
  sunk=fire.issuperset(boat)
  if sunk:
   for border in _wake(boat)-fire:chart[border]='foam'
  for cell in boat:
   chart[cell]='wreck' if sunk else 'hit' if cell in fire else 'ship' if open_deck else 'water'
 return chart

def _streak(grid,slot):
 row,col=divmod(slot,7)
 for dy,dx in ((1,0),(0,1),(1,1),(1,-1)):
  run=[slot]
  for direction in (1,-1):
   y,x=row+dy*direction,col+dx*direction
   while 0<=y<6 and 0<=x<7 and grid[y*7+x]==grid[slot]:
    run.append(y*7+x)
    y+=dy*direction
    x+=dx*direction
  if len(run)>=4:return run
 return []

class HeadToHead(Arcade):
 def pair_input(s,key,data,line):
  if s.kind in attractions:return s.arcade_input(key,data,line)
  act=s.stagecard['action']
  pick=data.get('vote')
  if act in ('flip','chest','higher'):
   bound={'flip':16,'chest':3,'higher':2}[act]
   if type(pick)!=int or not 0<=pick<bound:return
   if act=='flip' and s.stagecard['faces'][pick]:return
  elif act=='harbour':
   pick=data.get('boats')
   if not _legal(pick):return 'Проверьте расстановку кораблей'
  elif act=='fire':
   side=s.order.index(key)
   target=data.get('target',1-side if s.size==2 else None)
   if type(target)!=int or target not in s.stagecard['targets']:return 'Выберите флот соперника'
   if type(pick)!=int or not 0<=pick<100 or s.stagecard['maps'][target][pick]!='water':return 'Выберите свободную клетку'
   pick=(target,pick)
  elif act=='drop':
   if type(pick)!=int or not 0<=pick<7 or s.stagecard['grid'][pick]:return 'Выберите свободный столбец'
  elif act in ('lock','crack'):
   if len(line)!=4 or not line.isascii() or not line.isdigit() or len(set(line))!=4:return 'Введите четыре разные цифры'
   if act=='crack' and any(attempt[0]==line for attempt in s.stagecard['logs'][s.order.index(key)]):return 'Вы уже пробовали это число'
   pick=line
  else:return
  s.moves[key]=pick
  s.done.add(key)
  if s.done==s.active:s.cue()
 def _match(s,act,title,note='',**board):
  return (yield from s.scene(act,title,note,seconds=0,awaitAll=True,names=list(map(s.nick,s.order)),**board))
 def _podium(s,winner,note,**board):
  leaders=list(range(s.size)) if winner is None else winner if isinstance(winner,list) else [winner]
  for seat in leaders:s.pay(s.order[seat],50 if len(leaders)>1 else 100)
  label='Ничья' if len(leaders)>1 else 'Победа'
  yield from s.recap(label+' · '+', '.join(s.nick(s.order[i]) for i in leaders),note,names=list(map(s.nick,s.order)),**board)
 def _survivors(s,bars):
  return [k for k,hp in zip(s.order,bars) if hp>0]
 def _opponents(s,bars,i):
  return [(i+j)%s.size for j in range(1,s.size) if bars[(i+j)%s.size]>0]
 def fleet(s):
  manifest=yield from s._match('harbour','Расставьте флот','Корабли не должны касаться даже углами.',private={k:dict(plan=_launch()) for k in s.order})
  boats=[manifest[k] for k in s.order]
  fleet=[set(chain.from_iterable(group)) for group in boats]
  fire=[set() for _ in boats]
  afloat=[True]*s.size
  side=0
  salvo=0
  report='Попали — стреляйте ещё раз.'
  def maps(reveal=False):return [_radar(boat,fire[i],reveal) for i,boat in enumerate(boats)]
  last=None
  while True:
   targets=s._opponents(afloat,side)
   captain=s.order[side]
   aimed=s.now()
   shot=yield from s._match('fire','Стреляет '+s.nick(captain),report,who=[captain],maps=maps(),last=last,targets=targets,
                            private={k:dict(own=_radar(boats[i],fire[i],True)) for i,k in enumerate(s.order)})
   enemy,cell=shot[captain]
   last=[enemy,cell]
   fire[enemy].add(cell)
   hit=cell in fleet[enemy]
   sunk=any(cell in boat and fire[enemy].issuperset(boat) for boat in boats[enemy])
   report=f"{s.nick(captain)} → {s.nick(s.order[enemy])} · {'АБВГДЕЖЗИК'[cell%10]}{cell//10+1} · "+('Потоплен!' if sunk else 'Попадание!' if hit else 'Мимо')
   salvo=salvo+1 if hit else 0
   if hit:
    log=s.stats[captain]
    rewards=['попадание']
    if s.now()-aimed<=4:
     rewards.append('скорость')
     log['broadside']+=1
    if salvo>1:
     rewards.append(f'серия ×{salvo}')
     log['salvo']=max(log['salvo'],salvo)
    if sunk:
     log['wrecks']+=1
     rewards.append('потопление')
    s.pay(captain,len(rewards),'on_target')
    report+=f" +{len(rewards)} · "+' + '.join(rewards)
   if fleet[enemy]<=fire[enemy]:
    s.stats[captain]['armadas']+=1
    afloat[enemy]=False
    if sum(afloat)==1:break
   if not hit:side=s._opponents(afloat,side)[0]
  prize=100*(s.size-1)
  s.pay(s.order[side],prize)
  yield from s.recap(f'Победа · {s.nick(s.order[side])} +{prize}',report,names=list(map(s.nick,s.order)),maps=maps(True),last=last)
 def gravity(s):
  grid=[0]*42
  slot=None
  for move in range(42):
   side=move%s.size
   player=s.order[side]
   chosen=yield from s._match('drop','Ходит '+s.nick(player),'Выберите столбец для фишки.',who=[player],grid=grid,last=slot)
   slot=next(i for i in range(35+chosen[player],-1,-7) if not grid[i])
   grid[slot]=side+1
   streak=_streak(grid,slot)
   if streak:break
  yield from s._podium(side if streak else None,'Четыре в ряд!' if streak else 'Поле заполнено',grid=grid,last=slot,streak=streak)
 def cipher(s):
  secrets=yield from s._match('lock','Загадайте свой код','Четыре разные цифры. Ноль в начале разрешён.')
  logs=[[] for _ in s.order]
  while True:
   attempts=yield from s._match('crack',f'Попытка {len(logs[0])+1}','Бык — цифра на своём месте. Корова — верная цифра на другом месте.',logs=logs,private={k:dict(mine=secrets[k],seeking=s.nick(s.order[(i+1)%s.size])) for i,k in enumerate(s.order)})
   winners=[]
   for side,k in enumerate(s.order):
    code=secrets[s.order[(side+1)%s.size]]
    probe=attempts[k]
    exact=sum(a==b for a,b in zip(probe,code))
    logs[side].insert(0,[probe,exact,len(set(probe)&set(code))-exact])
    if exact==4:winners.append(side)
   if winners:break
  yield from s._podium(winners,'Коды раскрыты',logs=logs,codes=[secrets[k] for k in s.order])

 def twins(s):
  deck=sample(list('🍒🦊🐳🍩🎸🚀🐸🌵')*2,16)
  visible=['']*16
  cursor=0
  while '' in visible:
   hunter=s.order[cursor]
   for count in (1,2):
    picked=yield from s._match('flip','Ходит '+s.nick(hunter),f'Откройте карту · {count} из 2',who=[hunter],faces=visible)
    cell=picked[hunter]
    visible[cell]=deck[cell]
    if count==1:first=cell
   twin=deck[first]==deck[cell]
   if twin:s.pay(hunter,25)
   yield from s.scene('reveal','Пара! +25' if twin else 'Мимо',s.nick(hunter),seconds=2,faces=visible,flash=[first,cell],names=list(map(s.nick,s.order)),pause=True)
   if not twin:
    visible[first]=visible[cell]=''
    cursor=(cursor+1)%s.size
  yield from s.recap('Все пары найдены',faces=visible,names=list(map(s.nick,s.order)))
 def loot(s):
  for trip in range(1,6):
   coins=sample(range(60,211,15),3)
   bets=yield from s._match('chest',f'Вылазка {trip} из 5','Выберите тайник. Если туда придут другие, придётся делиться.',coins=coins)
   crews=[[s.nick(k) for k in s.order if bets[k]==i] for i in range(3)]
   cuts=[value//len(team) if team else 0 for value,team in zip(coins,crews)]
   for k,i in bets.items():s.pay(k,cuts[i])
   yield from s.scene('reveal','Делим добычу',seconds=4,crews=crews,coins=coins,cuts=cuts,pause=True,names=list(map(s.nick,s.order)))
  yield from s.recap('Золотая лихорадка',names=list(map(s.nick,s.order)))
 def rise(s):
  sky=sample(range(1,100),8)
  streak=dict.fromkeys(s.order,0)
  for step,(before,after) in enumerate(zip(sky,sky[1:]),1):
   bets=yield from s._match('higher',f'Прогноз {step} из 7','Следующее число от 1 до 99. Числа не повторяются.',number=before,trail=sky[:step-1])
   awards=[]
   for k in s.order:
    streak[k]=streak[k]+1 if bets[k]==int(after>before) else 0
    bonus=10*(streak[k]+1) if streak[k] else 0
    s.pay(k,bonus)
    awards.append([s.nick(k),bets[k],bonus])
   yield from s.scene('reveal','Выше!' if after>before else 'Ниже!',seconds=3,number=after,trail=sky[:step],predictions=awards,names=list(map(s.nick,s.order)),pause=True)
  yield from s.recap('Семь прогнозов',names=list(map(s.nick,s.order)))
