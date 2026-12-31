from random import choice,sample,randint,shuffle
from collections import Counter
import time
from answers import folded
from repertoire import Deck,shows,material
from trivia import shelves,alternatives,take,question_parts

from pairs import HeadToHead,tabletop,attractions

from midnight import Midnight,midnight

from spotlight import Spotlight,spotlight,supplied,extra_deck

from atelier import Workshop,premieres
class FestivalGames(Workshop,Spotlight,Midnight,HeadToHead):
 def curtain(s,roster,settings,journal,custom):
  s.crowd=roster;s.prefs=settings;s.stats=journal.tally
  s.drawbag=Deck(supplied(settings,custom),extra_deck(settings))
  s.limit=settings['rounds']*(s.size if s.kind in ('dream','gesture','familiar','witness') else 1)
  if s.kind=='badtake':s.limit=settings['count']
  s.lines=s.perform()
  s.cue()
 def cue(s):
  try:next(s.lines)
  except StopIteration:s.open('end')
 def nick(s,key):return s.crowd[key]['name']
 def scene(s,action,title,note='',*,private=None,who=None,seconds=None,**decor):
  s.stagecard=dict(action=action,title=title,note=note,**decor)
  s.aside=private or {}
  s.active=set(s.order if who is None else who)
  if action=='reveal':s.active=set()
  s.moves={}
  if not s.active and action!='reveal':return {}
  duration=seconds if seconds!=None else (s.prefs['art'] if action=='sketch' else s.prefs['write'])
  if action=='reveal' and seconds is None:duration=0
  s.open('event',duration)
  if decor.get('manual') or decor.get('awaitAll') or s.kind=='masks' and action!='reveal':s.autotime=0
  yield
  for k,d in s.drafts.items():
   if k in s.moves or k not in s.active:continue
   if action=='sketch' and d['pic']:s.moves[k]=(d['pic'],d['line'])
   elif action=='say' and d['line'] and folded(d['line'])!=folded(s.aside.get(k,{}).get('avoid','')):s.moves[k]=d['line']
  if action=='sketch':
   for k,(pic,caption) in s.moves.items():
    s.snapshots.append(dict(who=s.nick(k),pic=pic,line=caption or note or title))
  return s.moves
 def panel(s,key):
  return {**s.stagecard,**s.aside.get(key,{}),'participate':key in s.active,'needed':len(s.active)}
 def move(s,key,data,line,pic):
  if key not in s.active:return
  if s.stagecard['action']=='nameSong':return s.check_song(key,data)
  if s.kind in midnight:return s.midnight_move(key,data,line)
  if s.kind in tabletop and key not in s.done:return s.pair_input(key,data,line)
  if s.stagecard['action']=='duel':
   side=data.get('vote')
   if type(side)==int and side in (0,1):
    s.moves[key]=side
    s.done.add(key)
    if s.unlimited and s.done==s.active:s.cue()
   return
  if key in s.done:return
  panel=s.panel(key)
  action=panel['action']
  vote=data.get('vote')
  if action in ('choose','scale'):
   upper=101 if action=='scale' else len(panel['picks'])
   if type(vote)!=int or not 0<=vote<upper or vote in panel.get('blocked',[]):return
   answer=vote
  elif action in ('say','sketch','pin'):
   s.drafts[key]=dict(line=line,pic=pic if action=='sketch' else '')
   if not data.get('finish'):return
   if action=='sketch':
    if not pic:return 'Нарисуйте что-нибудь'
    s.stats[key]['art']+=1
    answer=(pic,line)
   else:
    if action=='pin' and (not line.isdigit() or len(line)!=panel['length']):return 'Проверьте длину кода'
    if not line:return 'Напишите ответ'
    if panel.get('avoid') and folded(panel['avoid'])==folded(line):return 'Не называйте секретное слово'
    s.stats[key]['letters']+=len(line)
    answer=line
  elif action=='ok':answer=True
  else:return
  s.moves[key]=answer;s.done.add(key)
  if s.done==s.active:s.cue()
 def perform(s):
  s.seen=set()
  routines=dict(twins=s.twins,loot=s.loot,rise=s.rise,fleet=s.fleet,gravity=s.gravity,cipher=s.cipher,quip=s.jokes,fakeart=s.decoy,tee=s.fashion,last=s.survival,mime=s.suspect,crew=s.suspect,percent=s.poll,quote=s.paper,pitch=s.lab,tribe=s.poll,dream=s.dream,beast=s.battle,spy=s.suspect,near=s.suspect,meme=s.macro,relay=s.wires)
  routines.update({tag:getattr(s,tag) for tag in attractions})
  routines.update({tag:getattr(s,tag) for tag in (*midnight,*spotlight,*premieres)})
  for s.turn in range(s.limit):
   s.order=s.order[1:]+s.order[:1]
   s.base=s.points.copy()
   yield from routines[s.kind]()
 def pay(s,k,amount,tag=None):
  s.points[k]+=amount
  if tag:s.stats[k][tag]+=1
 def recap(s,title,note='',**items):
  gains=[dict(name=s.nick(k),amount=s.points[k]-s.base[k]) for k in sorted(s.order,key=lambda k:s.points[k]-s.base[k],reverse=True)]
  yield from s.scene('reveal',title,note,gains=gains,**items)
 def vote(s,labels,works,title,note='',worth=50,**extra):
  works=list(works)
  shuffle(works)
  choices=[dict(**labels[k]) for k in works]
  judges=[k for k in s.order if set(works)-{k}]
  if s.kind in ('beast','quip') and set(judges)-set(works):judges=list(set(judges)-set(works))
  ballots=yield from s.scene('choose',title,note,who=judges,tiles=choices,picks=[f'№ {i+1}' for i in range(len(works))],private={k:dict(blocked=[works.index(k)]) for k in works},**extra)
  counts=Counter(works[v] for v in ballots.values())
  for k,v in counts.items():
   s.pay(k,v*worth)
   s.stats[k]['fans']=max(s.stats[k]['fans'],v)
  for k in ballots:s.stats[k]['votes']+=1
  reveal=[dict(**labels[k],author=s.nick(k),stars=counts[k]) for k in works]
  return counts,reveal
 def jokes(s):
  groups=[s.order[i:i+2] for i in range(0,s.size,2)]
  if len(groups[-1])==1:groups[-2:]=[groups[-2]+groups[-1]]
  prompts={k:q for team in groups for q in [s.drawbag.pick('quip')] for k in team}
  answers=yield from s.scene('say','Напишите самую смешную реплику',private={k:dict(secret=q) for k,q in prompts.items()})
  for i,team in enumerate(groups):
   cards={k:dict(text=answers[k]) for k in team if k in answers}
   tally,art=yield from s.vote(cards,cards,prompts[team[0]],'Голосуйте за лучшую реплику. За себя нельзя.',100)
   yield from s.scene('reveal',prompts[team[0]],context=f'Дуэль {i+1} из {len(groups)}',tiles=art)
  if len(groups)>1:yield from s.recap('Короли микрофона')
 def macro(s):
  subject=s.drawbag.pick('meme')
  if not s.turn or not s.posters:s.posters=sample(range(9),9)
  poster=[s.posters.pop(),subject]
  words=yield from s.scene('say','Допишите нижнюю строчку мема',poster=poster)
  deck={k:dict(text=t,poster=poster) for k,t in words.items()}
  _,cards=yield from s.vote(deck,deck,'Какой мем отправим в общий чат?')
  yield from s.recap('Разбор мемов',tiles=cards)
 def paper(s):
  prompts={k:s.drawbag.pick('quote') for k in s.order}
  first=yield from s.scene('say','Ответьте честно и коротко',private={k:dict(secret=v) for k,v in prompts.items()})
  source={k:s.order[i-1] for i,k in enumerate(s.order)}
  frame=yield from s.scene('say','Придумайте новый вопрос к чужому ответу','Чем нелепее получится интервью, тем лучше.',private={k:dict(secret=first.get(v,'Без комментариев')) for k,v in source.items()})
  headlines={k:dict(text=caption,sub='«'+first.get(source[k],'Без комментариев')+'»') for k,caption in frame.items()}
  votes,_=yield from s.vote(headlines,headlines,'Выберите самое смешное интервью')
  original=[dict(**headlines[k],author=s.nick(k),stars=votes[k],foot=s.nick(source[k])+' отвечал на вопрос «'+prompts[source[k]]+'»') for k in headlines]
  yield from s.recap('Как всё было',tiles=original)
 def lab(s):
  trouble=yield from s.scene('say','Что ужасно раздражает в быту?','Придумайте проблему для чужого изобретения.')
  problems={k:trouble.get(s.order[i-1]) or s.drawbag.pick('pitch') for i,k in enumerate(s.order)}
  inventions=yield from s.scene('sketch','Придумайте и нарисуйте решение','Дайте изобретению название и продайте его в одной фразе.',caption='Название и рекламная фраза',private={k:dict(secret=v) for k,v in problems.items()})
  works={k:dict(pic=p,text=t or 'Прототип',sub=problems[k]) for k,(p,t) in inventions.items()}
  _,show=yield from s.vote(works,works,'Во что вложить деньги?','У каждого инвестора 100 монет.',100)
  yield from s.recap('Инвестиции собраны','За каждого инвестора +100',tiles=show)
 def fashion(s):
  brief=s.drawbag.pick('tee')
  looks=yield from s.scene('sketch',brief,'Нарисуйте принт и напишите отдельный слоган. Они уйдут разным модельерам.',caption='Слоган для футболки')
  cuts={}
  for i,k in enumerate(s.order):
   design=s.order[i-1];writer=s.order[i-2]
   cuts[k]=(design,writer,looks.get(design,('',''))[0],looks.get(writer,('','Без слов'))[1])
  palette=['Лимон','Лаванда','Мята','Коралл','Небо','Молоко']
  shades=yield from s.scene('choose','Соберите коллекцию','Выберите цвет для принта и фразы, которые вам достались.',picks=palette,private={k:dict(tiles=[dict(pic=v[2],text=v[3],tee=5)]) for k,v in cuts.items()})
  labels={k:dict(pic=v[2],text=v[3],tee=shades.get(k,5)) for k,v in cuts.items() if v[2]}
  tally,art=yield from s.vote(labels,labels,'Что наденем завтра?','Голос приносит 50 модельеру и по 20 авторам принта и слогана.')
  for k,n in tally.items():
   for helper in cuts[k][:2]:s.pay(helper,20*n)
  yield from s.recap('Модный показ',tiles=art)
 def dream(s):
  teller,*seekers=s.order
  spread=sample(range(64),4*s.size)
  hands={k:dict(cards=spread[i*4:i*4+4],picks=list('1234')) for i,k in enumerate(s.order)}
  name=s.nick(teller)
  drawn=yield from s.scene('choose',name+' выбирает сон','Рассказчик, выберите карту для своей ассоциации.',who=[teller],private={teller:hands[teller]})
  if not drawn:
   yield from s.recap('Рассказчик пропустил ход')
   return
  secret=hands[teller]['cards'][drawn[teller]]
  phrase=yield from s.scene('say',name+' придумывает ассоциацию','Подскажите так, чтобы вас поняли лишь некоторые.',who=[teller],private={teller:dict(cards=[secret])})
  if not phrase:
   yield from s.recap('Без подсказки сон растаял')
   return
  clue='«'+phrase[teller]+'»'
  traps=yield from s.scene('choose',clue,'Выберите из своих карт ту, которая лучше всего подходит к подсказке.',who=seekers,private={k:hands[k] for k in seekers})
  owners=sample(s.order,s.size)
  gallery=[secret if k==teller else hands[k]['cards'][traps.get(k,0)] for k in owners]
  ballot={k:dict(blocked=[owners.index(k)]) for k in seekers}
  guesses=yield from s.scene('choose',clue,'Где карта рассказчика? За свою голосовать нельзя.',cards=gallery,picks=list(range(s.size)),private=ballot,who=seekers,seconds=0,awaitAll=True)
  support=[[s.nick(k) for k,v in guesses.items() if v==i] for i in range(s.size)]
  true=owners.index(teller)
  hits=len(support[true])
  if 0<hits<len(seekers):s.pay(teller,100)
  for seeker,v in guesses.items():
   s.stats[seeker]['votes']+=1
   if v==true:s.pay(seeker,80)
   else:s.pay(owners[v],30)
  yield from s.recap(clue,f'Рассказчик · {name}. Угадали {hits} из {len(seekers)}.',cards=gallery,original=true,authors=list(map(s.nick,owners)),support=support)
 def battle(s):
  test=s.drawbag.pick('beast')
  rivals=yield from s.scene('sketch',test,'Создайте нового героя и придумайте ему имя.',caption='Имя героя')
  stand={k:dict(text=t or 'Таинственный герой',pic=p) for k,(p,t) in rivals.items()}
  ladder=list(stand)
  shuffle(ladder)
  while len(ladder)>1:
   promoted=[]
   for i in range(0,len(ladder),2):
    pair=ladder[i:i+2]
    if len(pair)==1:promoted+=pair;continue
    finalists=[stand[k] for k in pair]
    bout='Финал' if len(ladder)==2 else f'Бой {i//2+1} из {len(ladder)//2}'
    cries=yield from s.scene('duel',bout,test,seconds=15,fighters=finalists)
    heat=[sum(v==side for v in cries.values()) for side in (0,1)]
    tied=heat[0]==heat[1]
    winner=choice([0,1]) if tied else int(heat[1]>heat[0])
    crown=pair[winner]
    for fighter,count in zip(pair,heat):
     s.pay(fighter,10*count)
     s.stats[fighter]['fans']=max(s.stats[fighter]['fans'],count)
    for fan in cries:s.stats[fan]['votes']+=1
    s.pay(crown,50);promoted.append(crown)
    yield from s.scene('reveal','Победа · '+s.nick(crown),('Жребий при равном счёте · ' if tied else '')+'+50 за победу',seconds=5,fighters=finalists,heat=heat,winner=winner)
   ladder=promoted
  if ladder:s.pay(ladder[0],100)
  yield from s.recap('Чемпион арены' if ladder else 'Никто не вышел на арену',tiles=[dict(**stand[k],author=s.nick(k)) for k in ladder])
 def decoy(s):
  tasks={k:s.drawbag.pick('fakeart') for k in s.order}
  works=yield from s.scene('sketch','Нарисуйте тайную фразу','Не используйте буквы.',private={k:dict(secret=v) for k,v in tasks.items()})
  for owner,(pic,_) in works.items():
   audience=set(s.order)-{owner}
   lies=yield from s.scene('say','Придумайте ложную подпись','Рисунок игрока '+s.nick(owner),who=audience,image=pic)
   origin=tasks[owner];claims={};exact=set()
   for k,text in lies.items():
    if folded(text)==folded(origin):exact.add(k);s.pay(k,100,'hits');continue
    claims.setdefault(text.lower(),[]).append(k)
   for _ in range(5):
    if len(claims)>=3:break
    extra=s.drawbag.pick('fakeart')
    if folded(extra)!=folded(origin):claims.setdefault(extra,[])
   variants=[origin,*claims];shuffle(variants)
   picks=yield from s.scene('choose','Что было в задании?',image=pic,picks=variants,who=audience-exact,private={k:dict(blocked=[i for i,t in enumerate(variants) if k in claims.get(t,[])]) for k in audience})
   for k,i in picks.items():
    if variants[i]==origin:s.pay(k,100,'hits');s.pay(owner,30,'muse')
    for trickster in claims.get(variants[i],[]):s.pay(trickster,50,'trick')
   yield from s.scene('reveal',origin,'Художник · '+s.nick(owner),image=pic,tiles=[dict(text=v,sub=', '.join(map(s.nick,authors)),stars=sum(variants[i]==v for i in picks.values())) for v,authors in claims.items() if authors])
  yield from s.recap('Музей подделок')


 def poll(s):
  if s.kind=='percent':
   topic=s.drawbag.pick('percent')
   votes=yield from s.scene('choose',topic,'Анонимный опрос вашей компании',picks=['Да','Нет'])
   if not votes:
    yield from s.recap('Никто не ответил');return
   actual=round(100*list(votes.values()).count(0)/len(votes))
   guesses=yield from s.scene('scale',topic,'Сколько процентов ответивших выбрали «Да»?')
   for k,v in guesses.items():s.pay(k,max(0,100-2*abs(v-actual)),'hits' if v==actual else None)
   yield from s.recap(f'Да · {actual}%',f'Ответили {len(votes)}. Каждая единица ошибки стоит 2 очка.',tiles=[dict(text=str(v)+'%',author=s.nick(k)) for k,v in guesses.items()])
  else:
   topic,*choices=s.drawbag.pick('tribe').split(',')
   teams=['Молнии','Кометы']
   groups={k:i%2 for i,k in enumerate(s.order)}
   votes=yield from s.scene('choose',topic,'Отвечайте за себя. Ответы анонимны.',picks=choices)
   counts=Counter(votes.values())
   guesses=yield from s.scene('choose',topic,'Договоритесь в команде, какой ответ популярнее. При равенстве решает первый голос команды.',picks=choices,private={k:dict(secret=teams[t]+' · '+', '.join(s.nick(p) for p in groups if groups[p]==t)) for k,t in groups.items()})
   summary=[]
   for team in (0,1):
    ballot=Counter(v for k,v in guesses.items() if groups[k]==team)
    if not ballot:continue
    leader=ballot.most_common(1)[0][0]
    prize=100 if counts and counts[leader]==max(counts.values()) else 0
    for k in groups:
     if groups[k]==team:s.pay(k,prize)
    summary.append(f'{teams[team]} · {choices[leader]} (+{prize})')
   yield from s.recap('Выбор компании',' / '.join(summary),tiles=[dict(text=q,stars=counts[i]) for i,q in enumerate(choices)])
 def suspect(s):
  mode=s.kind
  hidden=set(sample(s.order,2 if mode=='crew' and s.size>=8 else 1))
  outsiders=set(s.order)-hidden
  evidence=[];locations=[];guess={};escape=set()
  cast=', '.join(map(s.nick,hidden))
  if mode=='spy':
   actual=s.drawbag.pick('spy')
   locations=sample([p for p in (s.drawbag.custom.get('spy') if len(s.drawbag.custom.get('spy',[]))>=10 else material['spy']) if p!=actual],9)+[actual];shuffle(locations)
   roles={k:dict(secret='Вы шпион! Выясните место.' if k in hidden else 'Вы здесь · '+actual) for k in s.order}
   yield from s.scene('ok','Где мы?','Задавайте друг другу вопросы вслух. Начинает '+s.nick(s.order[0])+'. Не называйте место. Нажмите «Готово», когда закончите обсуждение.',places=locations,private=roles,seconds=max(60,s.prefs['write']*3))
   guess=yield from s.scene('choose','Последний шанс шпиона','Шпион выбирает секретное место.',who=hidden,private={k:dict(picks=locations) for k in hidden},seconds=15)
   escape={k for k,i in guess.items() if locations[i]==actual}
   answer=actual+' · Шпион '+cast+(' угадал место!' if escape else ' не угадал')
  elif mode=='mime':
   actual=s.drawbag.pick('mime')
   yield from s.scene('ok','Подготовьтесь молча','Прочитайте задание, нажмите «Готово» и ждите сигнала.',seconds=15,private={k:dict(secret='Вам не дали задание. Повторяйте за соседями!' if k in hidden else actual) for k in s.order})
   yield from s.scene('wait','Сейчас! Покажите все вместе','Присмотритесь, кто повторяет за другими.',seconds=8,who=s.order)
   answer='Притворщик · '+cast+' · '+actual
  elif mode=='near':
   usual,special=sample(s.drawbag.pick('near').split(','),2)
   deal={k:special if k in hidden else usual for k in s.order}
   assoc=yield from s.scene('say','Дайте одну ассоциацию','Ни у кого нет подсказки, кому досталась подмена.',private={k:dict(secret=v,avoid=v) for k,v in deal.items()})
   evidence=[dict(author=s.nick(k),text=assoc.get(k,'…')) for k in s.order]
   answer=f'У большинства «{usual}». Подмена «{special}» · {cast}'
  else:
   for style,deck in [('say','crew'),('sketch','crewArt')]:
    usual,special=s.drawbag.pick(deck).split(',')
    clues=yield from s.scene(style,'Проверка экипажа','Не читайте задание вслух. Ответьте по-своему.',private={k:dict(secret=(special if k in hidden else usual)) for k in s.order})
    exhibit=[dict(author=s.nick(k),text=v if style=='say' else '',pic=v[0] if style=='sketch' else '') for k,v in clues.items()]
    evidence.extend(exhibit)
    yield from s.scene('reveal','Задание экипажа · '+usual,'Кому прислали другую инструкцию?',tiles=exhibit)
   answer='Чужаки на борту · '+cast
  choices=list(map(s.nick,s.order))
  ballots=yield from s.scene('choose','Кому не верите?','Каждый голосует один раз. При ничьей подозреваемый спасается.',tiles=evidence,picks=choices,private={k:dict(blocked=[s.order.index(k)]) for k in s.order},seconds=max(30,s.prefs['write']))
  totals=Counter(s.order[i] for i in ballots.values())
  best=max(totals.values(),default=0)
  top=[k for k in s.order if totals[k]==best]
  caught=set(top) if len(top)==1 else set()
  for k,i in ballots.items():
   if k in outsiders and s.order[i] in hidden:s.pay(k,100,'sleuth')
  for k in hidden:
   if k in escape or k not in caught:s.pay(k,150,'mask')
  yield from s.recap(answer,'За точный голос +100. За спасение +150.',tiles=[dict(text=s.nick(k),stars=totals[k],sub='Разоблачён' if k in caught&hidden else '') for k in s.order])
 def survival(s):
  lives={k:2 for k in s.order}
  for wave in range(1,7):
   active=[k for k,v in lives.items() if v]
   if len(active)<2:break
   topic=choice(list(shelves))
   record=take(topic,s.seen);s.seen.add(record[0])
   target=record[1][0];options=[target,*alternatives(record)];shuffle(options)
   life_text=' · '.join(s.nick(k)+' ♥'+str(lives[k]) for k in active)
   caption,question=question_parts(topic,record)
   replies=yield from s.scene('choose',question,f'Волна {wave}/6 · '+life_text,context=caption,picks=options,who=active)
   risk=set()
   for k in active:
    if k in replies and options[replies[k]]==target:s.pay(k,100,'hits')
    else:risk.add(k)
   if risk:
    if wave%2:
     code=''.join(str(randint(0,9)) for _ in range(3+wave//2))
     yield from s.scene('wait',code,context='Запомните код',seconds=4)
     rescue=yield from s.scene('pin','Повторите код по памяти','Ошиблись в вопросе? Сохраните жизнь!',length=len(code),seconds=12,who=risk)
    else:
     a,b,c=sample(range(3,15),3)
     code=str(a*b+c)
     rescue=yield from s.scene('pin',f'{a} × {b} + {c} = ?','Решите пример, чтобы сохранить жизнь.' if s.prefs.get('untimed') else 'Решите за 12 секунд, чтобы сохранить жизнь.',length=len(code),seconds=12,who=risk)
    for k in risk:
     if rescue.get(k)!=code:lives[k]-=1
     else:s.pay(k,25,'rescue')
   yield from s.scene('reveal','Ответ · '+target,('Спасательный код · '+code) if risk else 'Все ответили верно!',tiles=[dict(text=s.nick(k),sub='♥'*v or 'Выбыл') for k,v in lives.items()])
  for k,life in lives.items():
   if life:s.pay(k,700+100*life)
  yield from s.recap('Финиш','Оставшиеся в игре получают 700 и по 100 за каждую жизнь.')
 def wires(s):
  symbols=sample('★ ☀ ☾ ♣ ▲ ◆ ✿ ☂ ☕ ⚓ ✈ ♛ ☯ ✚ ⬟ ♫'.split(),s.size)
  stations=s.order[:];shuffle(stations)
  digits=[str(randint(0,9)) for _ in stations]
  keys={};private={}
  for i,k in enumerate(stations):
   slot=(i+1)%s.size
   keys[k]=digits[slot]+digits[i]
   private[k]=dict(secret=f'Ваша метка {symbols[i]} · Ваша цифра {digits[i]}',hint=f'Спросите цифру у владельца {symbols[slot]}. Введите сначала его цифру, потом свою.')
  answers=yield from s.scene('pin','Восстановите связь','У каждого свой код. Называйте вслух свою метку и цифру. Нужно подключить все станции.',private=private,length=2,seconds=max(30,s.prefs['write']*2))
  errors={k for k in stations if answers.get(k)!=keys[k]}
  if errors:
   second=yield from s.scene('pin','Резервная попытка','Зелёные станции помогают остальным. Ошибок · '+str(len(errors)),private=private,who=errors,length=2,seconds=20)
   answers.update(second)
  success=all(answers.get(k)==keys[k] for k in stations)
  for k in stations:
   if answers.get(k)==keys[k]:s.pay(k,150 if success else 50,'rescue')
  yield from s.recap('Есть связь!' if success else 'Сеть восстановлена частично','50 за ваш код и ещё 100 каждому за общую победу.',tiles=[dict(text=s.nick(k),sub=f'Код {keys[k]} · ответ '+answers.get(k,'—')) for k in stations])


