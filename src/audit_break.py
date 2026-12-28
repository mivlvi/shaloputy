import os
os.environ['PARTY_TEST']='yes'
import party as club
from pairs import _legal

bench=club.app.test_client()
def visit(actor='',action='',**fields):
 packet=dict(key=actor,action=action,stamp=club.table.stamp,host='' if actor else club.master,**fields)
 view=bench.post('/play',json=packet).get_json()
 assert view and 'error' not in view,view
 return view

instant=1000
club.clock=lambda:instant
crew=[c*32 for c in 'abcd']
for n,k in enumerate(crew):visit(k,'join',name=str(n))
visit(action='director',name='1')
for mode in ['coil','quiz','phone','fleet']:
 visit(action='start',room=dict(club.room,mode=mode,explain=False,rounds=1,automatic=False,untimed=False))
 if mode=='coil':assert visit(action='next')['serpent']
 assert not visit(crew[0],'pause')['paused']
 frozen=visit(crew[1],'pause')
 instant+=80
 visit(crew[1],'submit',vote=1)
 after=visit(action='next')
 assert after['paused'] and after['stamp']==frozen['stamp'] and after['left']==frozen['left']
 assert after.get('serpent')==frozen.get('serpent')
 assert visit(crew[0],'resume')['paused']
 assert not visit(action='resume')['paused']
 visit(action='reset')
for count in (4,3,2):
 if count<4:visit(crew[count],'leave')
 visit(action='start',room=dict(club.room,mode='fleet'))
 sea=club.table
 plans=[visit(k)['panel']['plan'] for k in sea.order]
 for k,hulls in zip(sea.order,plans):
  assert _legal(hulls)
  visit(k,'submit',boats=hulls)
 gunner=sea.order[0]
 visit(action='pause')
 instant+=90
 visit(gunner,'submit',target=1,vote=plans[1][0][0])
 assert not sea.done and not sea.points[gunner]
 visit(crew[1],'resume')
 for target,hulls in enumerate(plans[1:],1):
  for deck in sum(hulls,[]):
   instant+=1
   visit(gunner,'submit',target=target,vote=deck)
 assert sea.points[gunner]==170*(count-1)-1,sea.points
 assert sea.stats[gunner]['salvo']==20*(count-1)
 assert len(visit(action='next')['credits'])==5
 visit(action='reset')
visit(action='start',room=dict(club.room,mode='fleet'))
sea=club.table
first,second=sea.order
for k in sea.order:
 visit(k,'submit',boats=plans[0])
instant+=5
def shoot(k,cell):
 visit(k,'submit',vote=cell)
 return sea.points[k]
miss=next(n for n in range(100) if n not in sum(plans[0],[]))
assert shoot(first,plans[0][0][0])==1
assert shoot(first,miss)==1 and shoot(second,miss)==0
assert shoot(first,plans[0][0][1])==3
assert shoot(first,plans[0][0][2])==6
print('Pause, permissions and fleet bonuses for 2–4 players OK')
