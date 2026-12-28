import random,time
from collections import Counter
from trivia import carousel,deal_quiz,sections,shelves,alternatives,take,options,collection,bluff_topics,decoys
from afterhours import festival_reel,night_movies
from answers import folded,accepted


minds=('quiz','smart','bluff')
from oddities import TallTales,boxes,MIX
class Arena(TallTales):
 def launch_questions(s,prefs,people,journal):
  s.rules=prefs.copy();s.people=people;s.journal=journal
  s.limit=3*s.rules['heat']+1 if s.kind=='smart' else s.rules['count']
  s.personal=s.kind=='quiz' and prefs['topic']=='Свои вопросы' and bool(journal.packs.get('quiz'))
  s.chapter=prefs.get('subtopic','') if s.kind=='quiz' else ''
  if s.chapter:
   pool=sections[prefs['topic']][s.chapter]
   s.limit=min(len(pool),s.limit)
   s.branch=deal_quiz(prefs["topic"],s.chapter,s.limit)
  if s.personal:
   s.private_pool=random.sample(journal.packs['quiz'],len(journal.packs['quiz']))
   s.limit=min(s.limit,len(s.private_pool))
  s.available=bluff_topics if s.kind=='bluff' else list(shelves)
  if prefs['topic']=='Поп-микс':s.available=list(collection)
  s.bonus=night_movies(prefs) if s.kind in ('quiz','smart') else None
  if s.bonus:
   s.available.append(s.bonus)
   s.screening=festival_reel(prefs)
  s.exhausted=set();s.lineup=[];s.completed=[];s.times={}
  s.odd=s.kind=='bluff' and prefs['topic'] in (MIX,*boxes)
  if s.odd:s.begin_tales()
  else:s.ask()
 def ask(s):
  if s.turn>=s.limit:s.open('end');return
  s.final=s.kind=='smart' and s.turn==s.limit-1
  if s.kind=='smart' and not s.final and len(s.completed)<=s.turn//s.rules['heat']:
   s.menu=random.sample([t for t in s.available if t not in s.completed],3)
   s.open('topic',12);return
  if s.kind!='smart' or s.final:
   if not s.lineup:
    s.lineup=random.sample(s.available,len(s.available))
   chosen=s.rules['topic']
   s.subject=chosen if s.kind!='smart' and chosen in s.available else (carousel(("topics",tuple(s.available)),s.available) if s.kind=="quiz" and not s.personal else s.lineup.pop())
  s.leaf=''
  s.film=not s.personal and s.subject==s.bonus
  if s.film:
   prompt,names,s.fakes=s.screening.pop()
   s.item=(prompt,names,s.subject)
  elif s.personal:
   s.subject='Свои вопросы'
   prompt,gold,*s.fakes=[part.strip() for part in s.private_pool.pop().split('|')]
   s.item=(prompt,[gold],s.subject)
  elif s.chapter:s.item=s.branch.pop()
  elif s.kind=="quiz":
   lanes=sections[s.subject]
   open_lanes=[tag for tag,cards in lanes.items() if any(q[0] not in s.exhausted for q in cards)]
   leaf=carousel(("chapters",s.subject),open_lanes)
   s.leaf=leaf
   s.item=deal_quiz(s.subject,leaf,1,s.exhausted)[0]
  else:s.item=take(s.subject,s.exhausted)
  s.exhausted.add(s.item[0])
  s.stakes={};s.out=[];s.gain=Counter();s.claims={};s.times={}
  if s.final:s.open('stake',15)
  elif s.kind=='bluff':s.open('invent',s.rules['write'])
  else:s.question()
 def question(s):
  s.menu=[]
  if s.kind=='smart' and not s.final or s.kind=='quiz' and not s.rules['typed']:
   s.menu=[s.item[1][0],*(s.fakes if s.personal or s.film else alternatives(s.item))]
   random.shuffle(s.menu)
  s.open('question',s.rules['write'])
 def valid(s,line):
  if getattr(s,'personal',False) or getattr(s,'film',False):return accepted(line,s.item[1],{folded(v) for v in s.fakes})
  if s.subject in collection:
   rejected={folded(v) for v in decoys[s.item[0]]}
   return accepted(line,s.item[1],rejected)
  if s.subject=='Анаграммы' and sorted(folded(line))==sorted(folded(s.item[1][0])) and folded(line) in {folded(q) for q in options['Анаграммы']}:return True
  if s.subject in ('Счёт','Логика','Римские числа'):
   return line.strip().upper()==s.item[1][0].upper()
  return accepted(line,s.item[1],{folded(v) for v in options[s.item[2]]})
 def respond(s,key,data,line):
  if s.odd:return s.record_tale(key,data,line)
  if key in s.done or s.phase=='explain':return
  if s.kind=='quiz' and s.phase=='question' and s.rules['typed'] and 'vote' in data:return
  if s.phase in ('invent','question') and (s.phase=='invent' or not s.menu):
   s.drafts[key]=dict(line=line)
   if not data.get('finish') or not folded(line):return
   if s.phase=='invent' and s.valid(line):return 'Это верный ответ! Придумайте другой.'
  else:
   position=data.get('vote')
   if type(position)!=int:return
   if s.phase=='stake':
    if position not in [0,25,50,100]:return
    s.stakes[key]=s.points[key]*position//100
   else:
    if position not in range(len(s.menu)):return
    if s.phase=='detect' and key in s.claims.get(s.menu[position],[]):return
    s.ballots[key]=position
  s.times[key]=max(0,s.deadline-time.monotonic())
  s.done.add(key)
  if len(s.done)==s.size:s.resolve()
 def resolve(s):
  if s.odd:return s.next_tale()
  if s.phase=='explain':
   s.turn+=1;s.ask();return
  if s.phase=='topic':
   totals=Counter(s.ballots.values())
   s.subject=s.menu[max(range(len(s.menu)),key=lambda i:totals[i])]
   s.completed.append(s.subject)
   s.ask();return
  if s.phase=='stake':s.question();return
  gold=s.item[1][0]
  if s.phase=='invent':
   distinct={}
   for player,draft in s.drafts.items():
    text=draft['line']
    if not folded(text) or s.valid(text):continue
    unique=distinct.setdefault(folded(text),text)
    s.claims.setdefault(unique,[]).append(player)
   s.menu=[gold,*s.claims]
   for spare in alternatives(s.item,5):
    if len(s.menu)>=max(4,len(s.claims)+2):break
    if not s.valid(spare) and folded(spare) not in distinct:s.menu.append(spare)
   random.shuffle(s.menu);s.open('detect',s.rules['write']);return
  for k,p in s.people.items():
   reply=s.menu[s.ballots[k]] if k in s.ballots else s.drafts.get(k,{}).get('line','')
   hit=reply==gold if s.menu else s.valid(reply)
   if hit:
    s.journal.tally[k]['hits']+=1
    boost=round(50*s.times.get(k,0)/s.rules['write'])
    s.gain[k]+=100 if s.kind=='bluff' else 100+boost
    if s.kind=='smart' and not s.final:s.gain[k]*=len(s.completed)
   if s.final:s.gain[k]+=s.stakes.get(k,0)*(1 if hit else -1)
   for writer in s.claims.get(reply,[]):
    s.gain[writer]+=50
    s.journal.tally[writer]['trick']+=1
   s.out.append(dict(who=p['name'],reply=reply,hit=hit))
  for k,entry in zip(s.people,s.out):
   entry['gain']=s.gain[k]
   s.points[k]+=s.gain[k]
  s.open('explain')
 def public_question(s,key):
  if s.odd:return s.tale_view(key)
  stage=s.phase
  if stage=='topic':return dict(menu=s.menu,heat=len(s.completed)+1)
  view=dict(subject=s.subject+(' · '+s.chapter if s.chapter else ''),final=s.final,heat=len(s.completed),stake=s.stakes.get(key,0))
  if stage=='stake':return view
  view.update(prompt=s.item[0],menu=[] if stage=='invent' else s.menu)
  if not s.personal and not s.film and s.kind in ('quiz','smart'):
   label,divider,line=s.item[0].partition(' · ')
   chapter=s.chapter or s.leaf or next((tag for tag,group in sections[s.subject].items() if s.item in group),'')
   view['subject']=' · '.join(dict.fromkeys(filter(None,[s.subject,chapter,label if divider and label.strip('«»')!=chapter else ''])))
   view['question']=line if divider else s.item[0]
  if stage=='detect':view['blocked']=[i for i,v in enumerate(s.menu) if key in s.claims.get(v,[])]
  if stage=='explain':
   view.update(correct=s.item[1][0],results=s.out,authors=[dict(text=v,by=[s.people[k]['name'] for k in ks]) for v,ks in s.claims.items()])
  return view

