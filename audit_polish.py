import os
os.environ['PARTY_TEST']='yes'
import party
from awards import Festival
from types import SimpleNamespace
from spotlight import themed_hand,late_words,spicy,shortlist,extra_deck
from trivia import sections
book=Festival()
book.archive.execute("INSERT INTO podium(match,mode,alias,nickname,avatar,score,victory) VALUES('before','quiz','старый','Старый',0,1,1)")
for number,(token,name,previous) in enumerate([('a','Новый','Старый'),('a','Последний','Новый'),('b','Новый','Старый')]):
 book.identify(token,name,number,previous)
 crowd={token:dict(name=name,face=number)}
 book.start(crowd)
 book.finish(SimpleNamespace(stamp=str(number),kind='quiz',points={token:2}),crowd)
assert [(p['wins'],p['name']) for p in book.chart]==[(3,'Последний'),(1,'Новый')],book.chart
print('Rename OK')
for mode,labels in shortlist.items():
 if spicy not in labels:continue
 prefs=dict(party.room,mode=mode,adult=True)
 if mode in ('phone','stage','gesture'):assert set(themed_hand(prefs)).intersection(late_words.split('|'))
 elif mode not in ('nominate','familiar','comic'):assert extra_deck(prefs),mode
 assert not extra_deck(dict(prefs,adult=False))
print('Adult pools OK')
party.urls=['http://127.0.0.1:8898']
client=party.app.test_client()
def post(action='',**data):
 return client.post('/play',json=dict(action=action,host=party.master,stamp=party.table.stamp,**data)).get_json()
post('join',key='a'*32,name='Player',face=1)
for topic in ('Сериалы','Угадай фильм','Поп-микс'):
 size=len(sections[topic]) if topic in sections else 10
 labels=[]
 for turn in range(size):
  state=post('start',room=dict(party.room,mode='quiz',topic=topic,subtopic='',count=10))
  assert ' · ' not in state['question']
  labels.append(state['subject'].split(' · ')[int(topic!='Поп-микс')])
  post('reset')
 assert len(set(labels))==size,labels
print('Rotation across matches OK')
