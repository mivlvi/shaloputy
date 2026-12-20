import os
os.environ['PARTY_TEST']='yes'
import party
from masks import mask_topics
from time import monotonic
for n in (2,3,4,16):
 party.seats.clear()
 party.seats.update({str(j):dict(name='Guest'+str(j),face=j,seen=monotonic()) for j in range(n)})
 for topic in mask_topics:
  party.room.update(mode='masks',rounds=1,maskTopic=topic,maskCap=5,automatic=True,forehead=False)
  desk=party.Table()
  desk.begin()
  seq=desk.order[:]
  if topic==mask_topics[-1]:
   for k in seq:desk.play(k,dict(line='Кенгуру '+k))
  secrets={k:next(row['word'] for row in desk.panel(seq[i-1])['neighbours'] if row['name']==desk.nick(k)) for i,k in enumerate(seq)}
  assert len(set(secrets.values()))==n
  for k in seq:
   assert secrets[k] not in [row['word'] for row in desk.panel(k)['neighbours']]
  assert 'neighbours' not in desk.panel('host')
  for j,k in enumerate(seq):
   assert desk.active=={k} and not desk.autotime
   desk.play(k,dict(line='Я живой?',vote=0))
   assert desk.panel(k)['action']=='jury' and not desk.panel(k)['hint']
   desk.play(k,dict(vote=0))
   assert not desk.moves
   for v in seq:
    if v!=k:desk.play(v,dict(vote=0 if j==0 else 2))
   assert not desk.points[k] and not desk.panel(k)['answer']
   desk.advance()
  for j,k in enumerate(seq):
   if j%2:desk.play(k,dict(vote=1,line=secrets[k]))
   else:
    desk.play(k,dict(vote=1))
    for v in seq:
     if v!=k:desk.play(v,dict(vote=0))
   assert desk.points[k]==95 and desk.panel(k)['answer']==secrets[k]
   desk.advance()
  assert desk.stagecard['action']=='reveal'
  desk.advance()
  assert desk.phase=='end'
 print(n,'players, all topics passed')
party.room.update(forehead=True,maskTopic=mask_topics[0])
desk=party.Table()
desk.begin()
for k in desk.order:desk.play(k,dict(vote=0))
assert desk.stagecard['action']=='brace'
desk.advance()
assert desk.stagecard['action']=='brace'
desk.deadline=monotonic()-1
desk.tick()
assert desk.stagecard['action']=='flash'
assert 'flash' not in desk.panel('host')
assert len(set(desk.panel(k)['flash'] for k in desk.order))==n
desk.deadline=monotonic()-1
desk.tick()
assert desk.stagecard['action']=='interview'
for _ in range(5*n):
 desk.advance()
 assert desk.stagecard['action']=='ruling'
 desk.advance()
assert desk.stagecard['action']=='reveal'
print('Forehead, skip and cap passed')
party.seats.clear()
party.seats.update({str(j):dict(name='Guest'+str(j),face=j,seen=monotonic()) for j in range(3)})
party.room.update(mode='masks',rounds=2,maskTopic=mask_topics[-1],forehead=False)
desk=party.Table()
desk.begin()
for turn in range(2):
 first,second,third=desk.order
 desk.play(first,dict(line='Капибара'))
 assert desk.play(second,dict(line='капибара'))
 desk.play(second,dict(line='Жук'))
 desk.play(third,dict(line='Сыр'))
 desk.play(first,dict(vote=1))
 desk.play(second,dict(vote=0))
 desk.play(third,dict(vote=1))
 assert desk.stagecard['title']=='Не знаю' and not desk.stagecard['answer']
 desk.advance()
 for k,answer in ((second,'Сыр'),(third,'Капибара'),(first,'Жук')):
  desk.play(k,dict(vote=1,line=answer))
  assert desk.stagecard['answer']==answer
  desk.advance()
 assert sum(desk.points.values())==(turn+1)*295
 desk.advance()
assert desk.phase=='end'
print('Duplicates, tied votes, multiple deals passed')
