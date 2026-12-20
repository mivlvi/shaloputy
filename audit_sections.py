import os
os.environ['PARTY_TEST']='yes'
import party
from trivia import sections,shelves
party.urls=['http://127.0.0.1:8898']
client=party.app.test_client()
def post(action='',who='',**data):
 response=client.post('/play',json=dict(action=action,host=party.master if not who else '',key=who,stamp=party.table.stamp,**data))
 assert response.status_code==200
 return response.get_json()
people=['%032x'%i for i in range(3)]
for n,k in enumerate(people):post('join',k,name='Pilot'+str(n),face=23-n)
lead=people[0]
post('director',lead,name='Pilot0')
assert not post('',lead)['remote']
post('director',name='Pilot0')
assert post('',lead)['remote']
post('director',lead,name='Pilot1')
assert post('',lead)['remote']
post('kick',lead,name='Pilot2')
assert len(post()['players'])==3
post('pack',lead,tag='quiz',text='a|b|c|d|e')
assert not post()['packs'].get('quiz')
assert set(sections)==set(shelves)
for topic,groups in sections.items():
 assert all(len(group)>=30 for group in groups.values())
 for label,group in groups.items():
  conf=dict(party.room,mode='quiz',topic=topic,subtopic=label,count=30)
  session=post('start',lead,room=conf)
  seen=set()
  assert session['limit']==30
  for step in range(session['limit']):
   assert session['prompt'] not in seen and session['prompt'] in {q[0] for q in group}
   seen.add(session['prompt'])
   assert len(set(session['menu']))==4
   assert post('next',lead)['phase']=='explain'
   session=post('next',lead)
  assert session['phase']=='end'
  post('reset',lead)
print('All',sum(map(len,sections.values())),'subtopics passed')
post('director',name=None)
assert post('start',lead,room=conf)['phase']=='lobby'
post('director',name='Pilot0')
post('leave',lead)
assert not post('join',lead,name='Pilot0')['remote']
assert not {'rally','vault','fuse','burrow','gloves','sonar','archery'}&party.minimum.keys()
print('Permissions and catalogue passed')
