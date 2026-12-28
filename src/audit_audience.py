import os
os.environ['PARTY_TEST']='yes'
import party
from spotlight import *
from afterhours import *
party.urls=['http://127.0.0.1:8898']
client=party.app.test_client()
def post(action='',who='',**data):
 reply=client.post('/play',json=dict(action=action,host=party.master if not who else '',key=who,stamp=party.table.stamp,**data))
 assert reply.status_code==200
 return reply.get_json()
pilot='a'*32
post('join',pilot,name='Хост',face=0)
post('director',name='Хост')
for tier in (friends,spicy,None):
 active=dict(party.room,mode='quiz',adult=tier==spicy,friends=tier==friends,topic='Все темы')
 lobby=post('settings',room=active)
 assert extra_shelf(lobby['room'])==tier
 assert extra_shelf(post('settings',pilot,room=dict(active,adult=not active['adult'],friends=not active['friends']))['room'])==tier
 for m,labels in lobby['categories'].items():
  assert set(labels)&{spicy,friends}==({tier} if tier and spicy in shortlist[m] else set())
 if tier:
  books=[party_lines[tier].split('|'),profiles[tier].splitlines(),word_sets[tier].split('|'),themes[tier].split('|')]
  print([len(group) for group in books])
  assert all(len(line.split('|'))==5 for line in books[1])
  assert all(len(set(group))==len(group) for group in books)
  for m in shortlist:
   if spicy in shortlist[m] and m not in ('nominate','comic','familiar','gesture','phone','stage'):assert extra_deck(dict(active,mode=m))
  movie=night_movies(active)
  assert movie in lobby['popular']
  page=post('start',pilot,room=dict(active,topic=movie,count=30))
  seen=set()
  for _ in range(30):
   assert page['subject']==movie and len(set(page['menu']))==4 and page['prompt'] not in seen
   seen.add(page['prompt'])
   assert party.table.valid(party.table.item[1][1])
   assert not any(party.table.valid(f) for f in party.table.fakes)
   post('next')
   page=post('next')
  assert page['phase']=='end'
  post('reset')
 else:
  assert not ({'Кино 18+','Кино для друзей'}&set(lobby['themes']))
  assert post('settings',pilot,room=dict(active,topic='Кино 18+'))['room']['topic']=='Все темы'
for source in (party_lines,profiles):
 assert not set(variants(source,mixed)).intersection(variants(source,spicy)+variants(source,friends))
print('All levels, films, access passed')
