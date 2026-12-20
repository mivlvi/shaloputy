import os
os.environ['PARTY_TEST']='yes'
import party,io,wave,tempfile,jukebox
from spotlight import *
from pathlib import Path
from time import monotonic
from PIL import Image
import base64
ink=io.BytesIO()
Image.new('RGB',(800,560),'blue').save(ink,'PNG')
uri='data:image/png;base64,'+base64.b64encode(ink.getvalue()).decode()
for n in (2,3,4,16):
 party.seats.clear()
 party.seats.update({str(j):dict(name='Guest'+str(j),face=j,seen=monotonic()) for j in range(n)})
 for mode in spotlight:
  if n<party.minimum[mode]:continue
  party.room.update(mode=mode,rounds=2,automatic=True)
  d=party.Table()
  d.begin()
  while d.phase=='event':
   action=d.stagecard['action']
   if action=='reveal':d.advance();continue
   if action=='wait':d.cue();continue
   assert action in ('choose','sketch')
   if d.kind=='familiar':assert not d.autotime
   for k in list(d.active):
    panel=d.panel(k)
    if action=='sketch':d.play(k,dict(pic=uri,finish=True))
    else:
     idx=next(i for i in range(len(panel['picks'])) if i not in panel.get('blocked',[]))
     if mode=='jukebox':idx=panel['picks'].index(d.composition)
     d.play(k,dict(vote=idx))
  assert d.phase=='end'
  total=sum(d.points.values())
  if mode=='nominate':assert total==2*n*10
  if mode=='familiar':assert total==2*n*(n-1)*110
  if mode=='jukebox':assert total==2*n*100
  if mode=='squiggle':assert total==2*n*50
  if mode=='likeness':assert total==2*(n-1)*75
  print(n,mode,'pass')
party.urls=['http://127.0.0.1:8898']
client=party.app.test_client()
def post(action='',who='',**data):
 res=client.post('/play',json=dict(host=party.master if not who else '',key=who,action=action,stamp=party.table.stamp,**data))
 assert res.status_code==200
 return res.get_json()
post('director',name='Guest0')
def configure(actor,**props):
 return post('settings',actor,room=dict(party.room,**props))
r=configure('0',adult=True,flavours={'nominate':'18+'},maskTopic='18+')
assert not r['room']['adult'] and not r['room']['flavours'] and r['room']['maskTopic']!='18+'
r=configure('',adult=True,flavours={'nominate':'18+'},maskTopic='18+')
assert r['room']['flavours']['nominate']=='18+'
r=configure('',adult=False)
assert not r['room']['flavours'] and r['room']['maskTopic']!='18+'
for tag,choices in catalogue(True).items():
 for label in choices:
  if label==library:continue
  r=post('start',room=dict(party.room,mode=tag,adult=True,flavours={tag:label}))
  assert r['room']['flavours'][tag]==label
  post('reset')
for t in tunes:
 with wave.open(io.BytesIO(jukebox.synth(t))) as track:assert track.getnframes()>22050
with tempfile.TemporaryDirectory() as location:
 jukebox.music_dir=Path(location)
 conf=dict(party.room,mode='jukebox',flavours={'jukebox':library})
 assert 'error' in post('start',room=conf)
 for j,t in enumerate(list(tunes)[:4]):(jukebox.music_dir/(str(j)+'.wav')).write_bytes(jukebox.synth(t))
 r=post('start',room=conf)
 link='/listen/'+r['panel']['clip']
 assert client.get(link).data[:4]==b'RIFF'
 assert client.get(link,environ_base={'REMOTE_ADDR':'192.0.2.2'}).status_code==403
 assert post('listen','0')['panel']['action']=='wait'
 assert post('listen')['panel']['action']=='choose'
 post('reset')
 assert client.get(link).status_code==404
print('All categories, permissions, music passed')

party.room.update(mode='party',playlist=list(spotlight),flavours={},adult=False)
d=party.Table()
d.begin()
for turn in range(500):
 if d.phase=='end':break
 if d.phase=='interval' or d.stagecard['action']=='reveal':
  d.advance()
  continue
 if d.stagecard['action']=='wait':
  d.cue()
  continue
 for k in list(d.active):
  board=d.panel(k)
  if board['action']=='sketch':d.play(k,dict(pic=uri,finish=True))
  else:d.play(k,dict(vote=next(j for j in range(len(board['picks'])) if j not in board.get('blocked',[]))))
assert d.phase=='end' and len(d.track)==5
print('Tournament passed')
