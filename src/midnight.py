from random import sample,choice,shuffle
from collections import Counter,defaultdict
from time import monotonic
from spotlight import themed_hand
from answers import scene as guessed

from masks import Masquerade,mask_show

midnight={
 'masks':mask_show,
 'coil':('🐍','Змейка Royale',2,'#90efbb','Каждый сам за себя. Ешьте искры и откусывайте хвосты. Врезались в себя — выбыли. При встрече голов побеждает длиннейшая змейка, при равенстве выбывают обе. Края арены соединены. Побеждает последний выживший. По истечении времени побеждает лидер среди выживших, при общей гибели считаем очки.'),
 'gesture':('🐊','Пантомима на спор',2,'#cef479','Покажите загаданное слово жестами, без звуков и букв. Остальные отвечают вслух или с телефона. Показывающий отмечает, кто угадал.'),
 'relics':('💰','Аукцион чудес',2,'#ffe091','У каждого 20 монет на 8 лотов. Ставки тайные. Платит победитель. При равной высшей ставке лот уходит следующей уникальной ставке. Собирайте одну стихию ради бонуса.'),
 'omens':('🃏','Стихийный замес',2,'#d7baff','Сыграйте карту хранителя и передайте остальные соседу. За совпадение со стихией поля получите +3, за уникальную стихию +2. Сильнейшие получают ещё 20 очков. Всего пять боёв.')
}
bearing=((0,-1),(1,0),(0,1),(-1,0))

class Ring:
 width,height=38,26
 def __init__(s,seats,now=monotonic):
  s.now=now
  s.launch=s.now()+3.5
  s.next=s.launch
  s.ticks=s.rim=0
  s.pellets=set()
  s.trails=[]
  s.headings=[]
  s.queue=[[] for _ in seats]
  s.boost=[0]*len(seats)
  s.totals=[0]*len(seats)
  s.clips=[]
  s.serial=0
  spots=[(6+8*i,4+6*j) for j in range(4) for i in range(4)]
  shuffle(spots)
  for col,row in spots[:len(seats)]:
   heading=1 if col<19 else 3
   s.trails.append([row*s.width+col-bearing[heading][0]*n for n in range(5)])
   s.headings.append(heading)
  s.scatter()
 def scatter(s):
  needed=18+len(s.trails)*2-len(s.pellets)
  if needed<=0:return
  free={r*s.width+c for r in range(s.rim,s.height-s.rim) for c in range(s.rim,s.width-s.rim)}
  free.difference_update(s.pellets,*s.trails)
  s.pellets.update(sample(sorted(free),min(needed,len(free))))
 def turn(s,index,direction):
  if type(direction)!=int or direction not in range(4) or not s.trails[index]:return
  pending=s.queue[index]
  facing=pending[-1] if pending else s.headings[index]
  if len(pending)<2 and (direction-facing)%2:pending.append(direction)
 def spark(s,cell,index,points):
  s.serial+=1
  s.clips=([ [s.serial,cell,index,points] ]+s.clips)[:16]
 def step(s):
  s.ticks+=1
  if s.ticks%60==0 and s.rim<8:
   s.rim+=1
   s.pellets={v for v in s.pellets if s.rim<=v%s.width<s.width-s.rim and s.rim<=v//s.width<s.height-s.rim}
  living=[i for i,t in enumerate(s.trails) if t]
  arrivals=defaultdict(list)
  cells={}
  heads={}
  lost=set()
  cuts={}
  for i in living:
   body=s.trails[i]
   cells.update({cell:(i,n) for n,cell in enumerate(body)})
   if s.queue[i]:s.headings[i]=s.queue[i].pop(0)
   dx,dy=bearing[s.headings[i]]
   y,x=divmod(body[0],s.width)
   def wrap(coord,span):
    return s.rim if coord>=span-s.rim else span-s.rim-1 if coord<s.rim else coord
   nx=wrap(x+dx,s.width) if dx else max(s.rim,min(s.width-s.rim-1,x))
   ny=wrap(y+dy,s.height) if dy else max(s.rim,min(s.height-s.rim-1,y))
   heads[i]=ny*s.width+nx
   arrivals[heads[i]].append(i)
  for cell,visitors in arrivals.items():
   if len(visitors)>1:
    longest=max(len(s.trails[i]) for i in visitors)
    champions=[i for i in visitors if len(s.trails[i])==longest]
    lost.update(i for i in visitors if len(champions)>1 or i!=champions[0])
    if len(champions)==1:s.totals[champions[0]]+=15*(len(visitors)-1)
   for i in visitors:
    if i in lost or cell not in cells:continue
    owner,offset=cells[cell]
    if owner==i:lost.add(i)
    elif offset==0:
     if heads[owner]==s.trails[i][0]:
      if len(s.trails[i])<=len(s.trails[owner]):lost.add(i)
      if len(s.trails[i])<len(s.trails[owner]):continue
     lost.add(owner)
     if i not in lost:s.totals[i]+=15;s.boost[i]+=3;s.spark(cell,i,15)
    else:
     cuts.setdefault(owner,[]).append((offset,i))
  for owner,bites in cuts.items():
   cursor=len(s.trails[owner])
   for offset,hunter in sorted(bites,reverse=True):
    size=cursor-offset
    s.boost[hunter]+=size
    s.totals[hunter]+=size*2
    s.spark(heads[hunter],hunter,size*2)
    cursor=offset
   s.trails[owner]=s.trails[owner][:cursor]
  for i in living:
   trail=s.trails[i]
   if i in lost:
    s.pellets.update(trail[1::2])
    s.spark(trail[0],i,-1)
    s.trails[i]=[]
    continue
   cell=heads[i]
   if cell in s.pellets:
    s.totals[i]+=1;s.boost[i]+=1;s.spark(cell,i,1)
   trail.insert(0,cell)
   if s.boost[i] and len(trail)<=72:s.boost[i]-=1
   elif len(trail)>2:trail.pop()
  s.pellets.difference_update(*s.trails)
  s.scatter()
 def roll(s):
  now=s.now()
  while s.next<=now and s.ticks<500:
   s.step()
   s.next+=.21-.006*s.rim
   if sum(map(bool,s.trails))<=1:return True
  return s.ticks>=500
 def frame(s):
  return dict(t=s.ticks,rim=s.rim,food=sorted(s.pellets),snakes=s.trails,dirs=s.headings,score=s.totals,fx=s.clips,start=max(0,s.launch-s.now()),period=210-6*s.rim)

class Midnight(Masquerade):
 def midnight_move(s,k,data,line):
  if k not in s.active or k in s.done:return
  if s.kind=='masks':return s.mark_mask(k,data,line)
  act=s.stagecard['action']
  pick=data.get('vote')
  if act=='slither':return s.ring.turn(s.order.index(k),pick)
  if act=='mimeword':
   if k==s.actor:
    if type(pick)!=int or not 0<=pick<s.size or s.order[pick]==k:return
    k=s.order[pick]
   elif not line or not guessed(line,s.secret):return 'Пока нет, попробуйте ещё!'
   s.moves[k]=True
   s.cue()
   return
  if type(pick)!=int or not 0<=pick<s.aside[k]['bound']:return
  s.moves[k]=pick;s.done.add(k)
  if s.done==s.active:s.cue()
 def _deal(s,action,title,detail,private,**props):
  return (yield from s._match(action,title,detail,private=private,**props))
 def coil(s):
  yield from s.scene('joinring','Каждый сам за себя','Повороты кнопками или свайпом. Золотые искры удлиняют змейку. Края соединены порталами, арена постепенно сужается.',private={k:dict(bound=1) for k in s.order},seconds=25,names=list(map(s.nick,s.order)))
  s.ring=Ring(s.order,s.now)
  yield from s.scene('slither','Змейка Royale',seconds=110,timed=True,names=list(map(s.nick,s.order)))
  survivors=[i for i,b in enumerate(s.ring.trails) if b]
  premium=max(100,max(s.ring.totals)+1-max(s.ring.totals[j] for j in survivors)) if survivors else 0
  for i,k in enumerate(s.order):
   s.pay(k,s.ring.totals[i]+(premium if i in survivors else 0))
  title='Уцелел · '+s.nick(s.order[survivors[0]]) if len(survivors)==1 else 'Время вышло' if survivors else 'Никто не выжил'
  yield from s.recap(title,(f'За выживание +{premium}. ' if premium else '')+'За голову +15, за сегмент +2, за искру +1.',names=list(map(s.nick,s.order)),finishRing=s.ring.frame())
 def gesture(s):
  s.actor=s.order[0]
  words=themed_hand(s.prefs)
  chosen=yield from s._match('charades','Показывает '+s.nick(s.actor),'Выберите слово на своём телефоне.',who=[s.actor],private={s.actor:dict(words=words,bound=4)},namesForActor=True)
  s.secret=words[chosen[s.actor]]
  result=yield from s.scene('mimeword','Показывает '+s.nick(s.actor),'Без слов и звуков. Отвечайте вслух или на телефоне.',private={s.actor:dict(secretWord=s.secret)},seconds=s.prefs['art'],names=list(map(s.nick,s.order)))
  winner=next(iter(result),None)
  if winner:s.pay(winner,100);s.pay(s.actor,60)
  yield from s.recap(s.secret,'Угадал · '+s.nick(winner) if winner else 'Время вышло',names=list(map(s.nick,s.order)))
 def relics(s):
  wallet=dict.fromkeys(s.order,20)
  gallery={k:[] for k in s.order}
  lots=sample(range(16),8)
  for turn,lot in enumerate(lots):
   if not any(wallet.values()):break
   bids=yield from s._deal('bid',f'Лот {turn+1} / 8','Побеждает самая высокая уникальная ставка. Ноль — пас.',{k:dict(bound=wallet[k]+1,purse=wallet[k],collection=gallery[k]) for k in s.order if wallet[k]},who=[k for k in s.order if wallet[k]],lot=lot,upcoming=lots[turn+1:turn+3])
   freq=Counter(bids.values())
   price=max((b for b in freq if freq[b]==1),default=0)
   award=0
   if price:
    winner=next(k for k in bids if bids[k]==price)
    wallet[winner]-=price
    award=(1+lot%4)*10+20*sum(v//4==lot//4 for v in gallery[winner])
    gallery[winner].append(lot)
    s.pay(winner,award)
   yield from s._cut('Лот забирает '+s.nick(winner) if price else 'Лот не продан',f'Цена {price} · +{award} очков' if price else 'Ставки совпали или все спасовали.',delay=4,lot=lot,bids=[bids.get(k,0) for k in s.order])
  yield from s.recap('Коллекции вечера','За каждую пару одной стихии +20.',names=list(map(s.nick,s.order)),portfolios=list(gallery.values()))
 def omens(s):
  pack=[]
  for _ in range(5):pack+=sample(range(16),16)
  stacks=[pack[i*5:i*5+5] for i in range(s.size)]
  terrain=sample([0,1,2,3],4)+[choice(range(4))]
  for turn,aura in enumerate(terrain):
   plays=yield from s._deal('invoke',f'Бой {turn+1} / 5','Выберите хранителя. Оставшиеся карты уйдут по кругу.',{k:dict(grip=stacks[i],bound=len(stacks[i])) for i,k in enumerate(s.order)},aura=aura,forecast=terrain[turn+1:turn+3])
   field=[stacks[i].pop(plays[k]) for i,k in enumerate(s.order)]
   harmony=Counter(v//4 for v in field)
   strength=[v%4+1+3*(v//4==aura)+2*(harmony[v//4]==1) for v in field]
   for i,k in enumerate(s.order):s.pay(k,strength[i]+20*(strength[i]==max(strength)))
   yield from s._cut('Сильнейшие · '+', '.join(s.nick(k) for i,k in enumerate(s.order) if strength[i]==max(strength)), 'Лидеры получают по 20 бонусных очков',delay=4,field=field,strength=strength,aura=aura)
   stacks=stacks[-1:]+stacks[:-1]
  yield from s.recap('Совет хранителей',names=list(map(s.nick,s.order)))

