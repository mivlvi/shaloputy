import sys
if __name__=='__main__' and sys.argv[1:]==['--apply-release']:
 from patches import switch
 switch()
 raise SystemExit
from collections import Counter
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import ipaddress,zipfile
import base64, io, secrets, socket, sys, threading, time, webbrowser, logging, random, re
from pathlib import Path
import numpy as np
from PIL import Image,ImageOps,ImageFilter
import qrcode
from flask import Flask,request,send_file,abort
from werkzeug.serving import make_server
from spotlight import friends,extra_shelf,catalogue,current,themed_hand,spicy,themes
from jukebox import library,records,synth
from carnival import FestivalGames
from masks import mask_topics
from pairs import duets
from repertoire import shows,material
from arena import Arena,minds,shelves,boxes,MIX
from trivia import collection,bluff_topics
from answers import scene
from afterhours import night_movies
from awards import Festival
from trivia import section_counts
from evening import Scrapbook,trophy,waiting
from patches import updates
festival=Festival(globals().get('room_archive'))
party_roll=Scrapbook()

home=Path(__file__).parent
studio=zipfile.ZipFile(home/'studio.zip')
brain=np.load(home/'brain.npz')
hidden,readout,topics=brain['arr_0'],brain['arr_1'],brain['labels'].tolist()
def inspect_art(uri,goal):
 if not uri:return 'Пусто',0
 try:
  frame=Image.open(io.BytesIO(base64.b64decode(uri.split(',')[1])))
  if frame.size!=(800,560):return 'Нет рисунка',0
  mask=ImageOps.invert(frame.convert('L')).point(lambda v:255 if v>24 else 0)
  box=mask.getbbox()
  if not box:return 'Пусто',0
  crop=mask.crop(box)
  extent=max(crop.size)
  thick=crop.resize(tuple(max(1,round(v*108/extent)) for v in crop.size)).filter(ImageFilter.MaxFilter(5))
  tile=ImageOps.pad(thick,(112,112)).resize((28,28),Image.Resampling.LANCZOS)
  guess=sum(np.maximum(0,(np.asarray(tile,dtype='f').flatten()/255)@hidden)@readout for tile in [tile,tile.transpose(Image.Transpose.FLIP_LEFT_RIGHT)])
  order=[topics[k] for k in guess.argsort()[::-1]]
  return ' · '.join(order[:3]),[100,60,30,0][min(3,order.index(goal))]
 except Exception:return 'Не разобрал',0

app=Flask(__name__,static_folder=None)
app.config['MAX_CONTENT_LENGTH']=1600000
lock=threading.RLock()
master=secrets.token_urlsafe(24)
urls=[]
doors=[]
shared_slot=0
common_voice=None
seats={}
room=dict(mode='phone',explain=False,untimed=False,reactions=True,region='all',movieText=False,songInput=False,adult=False,friends=False,flavours=({'jukebox':library} if len(records({'adult':False}))>=4 else {}),maskTopic=mask_topics[0],maskCap=10,forehead=False,art=int(os.getenv('RISOVKA_ART','75')),write=30,hard=False,custom=True,fade=False,finite=False,pen=False,rounds=1,count=10,heat=3,topic="Все темы",subtopic="",typed=False,automatic=False,playlist=["quiz","meme","near","bluff","quip"])
minimum=dict(phone=3,comic=2,stage=2,bot=1,quiz=1,smart=2,bluff=2)
minimum.update({name:info[2] for name,info in shows.items()})
minimum["party"]=1
clock=time.monotonic
class Table(Arena,FestivalGames):
 def __init__(s):
  s.held=None;s.intermission=0
  s.phase='lobby';s.queue=[];s.track=[];s.autotime=0;s.config=room
  s.stamp=secrets.token_hex(6)
  s.drafts={};s.done=set();s.points={k:0 for k in seats}
  s.books=[];s.hands={};s.ballots={};s.turn=0;s.limit=0;s.feed=[];s.deadline=0
 def now(s):
  return (clock() if s.held is None else s.held)-s.intermission
 def hold(s,freeze):
  if s.phase in ('lobby','end'):return
  if freeze and s.held is None:s.held=clock()
  elif not freeze and s.held is not None:
   s.intermission+=clock()-s.held
   s.held=None
 def begin(s):
  festival.start(seats)
  s.totals=Counter()
  if room['mode']=='party':
   s.queue=room['playlist'][:]
   if room['explain']:
    s.kind='party'
    s.open('brief')
    return
  s.start_leg()
 def start_leg(s):
  s.points={k:0 for k in seats}
  s.snapshots=[]
  s.turn=0;s.limit=0;s.hands={};s.deck=[];s.books=[];s.auto_wait=0
  s.autotime=0
  s.config=room if not s.queue else dict(room,mode=s.queue[len(s.track)],rounds=1,count=3,heat=1,subtopic='',topic=MIX if s.queue[len(s.track)]=='bluff' else 'Все темы')
  s.order=list(seats)
  random.shuffle(s.order)
  s.kind=s.config['mode']
  s.size=len(seats)
  if s.config['explain']:s.open('brief')
  else:s.deal()
 def deal(s):
  if s.kind in shows:s.curtain(seats,s.config,festival,festival.packs);return
  if s.kind in minds:s.launch_questions(s.config,seats,festival);return
  s.limit={'phone':s.size+s.size%2,'comic':s.size,'stage':s.size*s.config['rounds'],'bot':s.config['rounds']}[s.kind]
  s.books=[[] for _ in seats]
  s.decisions=[]
  s.deck=[]
  s.step()
 def book(s,key):
  shift=1 if s.kind=='phone' and s.turn==s.size else s.turn
  return s.books[(s.order.index(key)-shift)%s.size]
 def open(s,phase,seconds=0):
  if phase=='end':party_roll.seal(s,seats)
  if phase=='end' and s.queue:
   final=len(s.track)+1==len(s.queue)
   scale=200 if final else 100
   rating=[dict(name=seats[k]['name'],score=s.points[k],award=round(scale*(s.size-sum(x>s.points[k] for x in s.points.values()))/s.size) if s.points[k]>0 else 0) for k in sorted(seats,key=s.points.get,reverse=True)]
   for k,row in zip(sorted(seats,key=s.points.get,reverse=True),rating):s.totals[k]+=row['award']
   s.track.append(dict(game=s.kind,ranking=rating))
   s.points={k:s.totals[k] for k in seats}
   if final:s.kind='party';s.config=room;party_roll.crown(s.points)
   else:phase='interval'
  if phase=='end':s.credits=festival.finish(s,seats)
  s.phase=phase;s.stamp=secrets.token_hex(6)
  fixed=phase=='exact' or phase=='event' and (s.stagecard.get('timed') or s.stagecard['action'] in ('flash','brace','slither','reveal'))
  s.unlimited=bool(seconds and s.config.get('untimed') and not fixed)
  s.deadline=s.now()+seconds if seconds and not s.unlimited else 0
  s.autotime=s.now()+ (16 if phase in ('unmask','interval') else 10) if not seconds and phase not in ('end','brief') else 0
  s.done=set();s.drafts={};s.ballots={};s.feed=[]
 def step(s):
  if s.turn>=s.limit:
   if s.kind in ('phone','comic'):
    s.turn=0;s.limit=s.size;s.show()
   else:s.open('end')
   return
  s.hands={}
  if s.kind=='stage':
   s.artist=s.order[s.turn%s.size]
   s.hands[s.artist]=themed_hand(s.config)
   s.open('pick',15)
   return
  if s.kind=='bot':
   if not s.deck:s.deck=random.sample(topics,len(topics))
   s.goal=s.deck.pop()
   stage='draw'
  elif s.kind=='comic':
   stage='draw' if s.turn else 'story'
   if not s.turn:
    places=themes.get(current(s.config),'').split('|')
    s.starts={k:random.choice(themes[extra_shelf(s.config)].split('|') if extra_shelf(s.config) and i%3==0 else places) for i,k in enumerate(s.order)}
  else:
   if not s.turn:s.hands={k:themed_hand(s.config) for k in seats}
   stage='guess' if s.turn%2 else 'draw'
  s.open(stage,room['art'] if stage=='draw' else 0 if stage=='guess' else room['write'])
  if stage=='guess':s.autotime=0
 def show(s):
  if s.turn>=s.size:s.open('end');return
  s.verdict=None
  if s.kind=='phone':
   pages=s.books[s.turn]
   normalize=lambda word:' '.join(word.casefold().split())
   exact=not pages[-1].get('missing') and normalize(pages[0]['line'])==normalize(pages[-1]['line'])
   if exact:s.open('exact',3)
   else:s.open('meaning')
   return
  s.open('show')
  s.reveal=1;s.next_at=s.now()+3
 def entry(s,key):
  draft=s.drafts.get(key,{})
  return dict(who=seats[key]['name'],pic=draft.get('pic',''),line=draft.get('line',''),stars=0)
 def voters(s):return set(seats)
 def ready(s):
  if s.phase=='prize':return len(s.ballots)==s.size or not any(p['pic'] for p in s.books[s.turn])
  return all(clock()-seats[k]['seen']>15 for k in s.voters()-s.ballots.keys())
 def judged(s):
  yes=sum(s.ballots.values())
  exact=s.phase=='exact'
  s.verdict=dict(exact=exact,yes=yes,no=len(s.ballots)-yes,absent=0 if exact else s.size-len(s.ballots))
  s.decisions.append(s.verdict)
  s.open('prize',15)
 def advance(s):
  if s.phase in ('end','lobby'):return
  if s.phase=='guess' and len(s.done)<s.size:return
  if s.phase=='brief':
   if s.kind=='party':s.start_leg()
   else:s.deal()
   return
  if s.phase=='interval':s.start_leg();return
  if s.kind in shows:
   if s.kind=='jukebox' and s.stagecard['action']=='wait':s.missed=True
   if s.stagecard.get('awaitAll') or s.stagecard.get('timed') and s.now()<s.deadline:return
   if s.stagecard['action']=='duel' and s.now()<s.deadline:return
   s.cue();return
  if s.kind in minds:s.resolve();return
  if s.phase in ('meaning','exact'):
   if s.phase=='exact' or s.ready():s.judged()
   return
  if s.phase in ('show','prize'):
   personal=set(s.ballots)
   if s.phase=='prize':
    if not s.ready() and s.now()<s.deadline:return
    group=s.books[s.turn]
    winner=trophy(group,s.ballots,seats)
    for k in personal:festival.tally[k]['votes']+=1
    s.verdict['winner']=None
    if winner is not None:
     leaf=group[winner]
     s.verdict.update(winner=leaf['who'],support=leaf['stars'])
     leaf['cup']=True
     owner=next(k for k in seats if seats[k]['name']==leaf['who'])
     s.points[owner]+=1
     festival.tally[owner]['fans']=max(festival.tally[owner]['fans'],leaf['stars'])
    s.ballots={}
   elif s.reveal<len(s.books[s.turn]):
    s.reveal+=1;s.next_at=s.now()+3;return
   for voter,vote in s.ballots.items():
    if voter in personal:festival.tally[voter]['votes']+=1
    leaf=s.books[s.turn][vote]
    leaf['stars']+=1
    owner=next(k for k in seats if seats[k]['name']==leaf['who'])
    s.points[owner]+=1
    festival.tally[owner]['fans']=max(festival.tally[owner]['fans'],leaf['stars'])
  elif s.phase=='pick':
   s.goal=s.choice(s.artist);s.hands={};s.open('live',room['art']);return
  elif s.phase=='live':
   if s.entry(s.artist)['pic']:festival.tally[s.artist]['art']+=1
   s.outcome=[dict(s.entry(s.artist),line=s.goal)]
   s.snapshots.extend(s.outcome)
   s.open('review');return
  elif s.phase=='draw' and s.kind=='bot':
   s.outcome=[]
   for key in seats:
    leaf=s.entry(key)
    answer,bonus=inspect_art(leaf['pic'],s.goal)
    festival.tally[key]['bull']+=int(bonus==100)
    festival.tally[key]['art']+=int(bool(leaf['pic']))
    s.points[key]+=bonus
    s.outcome.append(dict(leaf,line=answer,stars=bonus))
    s.snapshots.append(dict(leaf,line=s.goal))
   s.open('review');return
  elif s.phase!='review':
   for key in seats:
    leaf=s.entry(key)
    if s.phase=='draw':
     leaf['line']=s.choice(key) if key in s.hands else ''
    else:
     leaf['missing']=not leaf['line']
     leaf['line']=leaf['line'] or 'Без ответа'
    marks=festival.tally[key]
    marks['art']+=int(bool(leaf['pic']))
    if s.phase!='draw':
     marks['letters']+=len(s.entry(key)['line'])
     if s.phase=='guess' and scene(s.entry(key)['line'],s.book(key)[0]['line']):marks['echo']+=1
    s.book(key).append(leaf)
  s.turn+=1
  if s.phase in ('show','prize'):s.show()
  else:s.step()
 def choice(s,key):
  line=s.entry(key)['line']
  return line if line and (room['custom'] or line in s.hands[key]) else s.hands[key][0]
 def tick(s):
  if s.held is not None:return
  if s.phase=='event' and s.stagecard['action']=='slither' and s.ring.roll():s.cue();return
  if s.autotime and room['automatic'] and s.now()>=s.autotime:
   if s.phase!='show' or s.reveal==len(s.books[s.turn]):s.advance();return
  if s.phase=='prize' and s.unlimited and s.ready():s.advance()
  elif s.deadline and s.now()>=s.deadline:s.advance()
  if s.phase=='show' and s.now()>=s.next_at and s.reveal<len(s.books[s.turn]):s.advance()
 def play(s,key,data):
  line=' '.join(str(data.get('line','')).split())[:110]
  pic=data.get('pic','')
  if not isinstance(pic,str) or not re.fullmatch('data:image/png;base64,[a-zA-Z0-9+/=]+',pic):pic=''
  if s.phase in ('end','lobby'):return
  if s.phase in ('interval','brief'):return
  if s.kind in shows:return s.move(key,data,line,pic)
  if s.kind in minds:return s.respond(key,data,line)
  if s.phase=='exact':return
  if s.phase=='meaning':
   if type(data.get('match'))==bool:s.ballots[key]=data['match']
   if len(s.ballots)==s.size:s.judged()
   return
  if s.phase in ('show','prize'):
   pages=s.books[s.turn]
   if s.phase=='show' and s.reveal<len(pages):return
   idx=data.get('vote')
   if type(idx)!=int or not 0<=idx<len(pages):return
   if pages[idx]['who']!=seats[key]['name'] and s.kind=='comic' and idx==0 or s.phase=='prize' and pages[idx]['pic']:s.ballots[key]=idx
   if s.phase=='prize' and s.unlimited and s.ready():s.advance()
   return
  if key in s.done or s.phase not in ('draw','story','pick','guess','live'):return
  if s.phase=='guess' and data.get('finish') and not line:return 'Напишите догадку'
  if s.phase=='live' and key!=s.artist:
   if not line:return
   if scene(line,s.goal):
    bonus=100 if s.unlimited else 20+round(80*max(0,s.deadline-s.now())/room['art'])
    festival.tally[key]['hits']+=1
    festival.tally[s.artist]['muse']+=1
    s.points[key]+=bonus;s.points[s.artist]+=30;s.done.add(key)
    line=f'Угадано! +{bonus}'
   s.feed=([seats[key]['name']+' · '+line]+s.feed)[:8]
   if len(s.done)==s.size-1:s.advance()
   return
  if s.phase=='pick' and key!=s.artist:return
  s.drafts[key]=dict(line=line,pic=pic)
  if data.get('finish') and s.phase!='live':
   if s.deadline and (pic or line and s.phase=='story'):
    festival.tally[key]['early']=max(festival.tally[key]['early'],int(s.deadline-s.now()))
   s.done.add(key)
   if s.phase=='pick' or len(s.done)==s.size:s.advance()
 def view(s,key,host):
  result=dict(paused=s.held is not None,phase=s.phase,stamp=s.stamp,room=s.config,host=host,me=seats.get(key,{}).get('name'),turn=s.turn+1,limit=s.limit,
   left=max(0,int(s.deadline-s.now()+.99)),players=[dict(name=p['name'],face=p['face'],points=s.points.get(k,0),ready=k in s.done or k in s.ballots,offline=clock()-p['seen']>10) for k,p in seats.items()])
  if host or key in seats:
   pending=waiting(s)
   top=max(s.points.values(),default=0)
   for k,p in zip(seats,result['players']):
    p['waiting']=k in pending
    p['crown']=k in party_roll.champions if not top or s.phase in ('lobby','end') else s.points.get(k)==top
   result.update(albumFull=party_roll.full,gallery=len(party_roll.index),cheers=party_roll.recent() if s.config['reactions'] else [],unlimited=getattr(s,'unlimited',False))
   if host and s.phase=='lobby':result['update']=updates.status()
  result['remote']=bool(seats.get(key,{}).get('director')) and not host
  result['director']=next((p['name'] for p in seats.values() if p.get('director')),None)
  if host or result['remote']:
   result['pings']=[round(p['rtt']) if 'rtt' in p and not view['offline'] else None for p,view in zip(seats.values(),result['players'])]
  if s.queue:result.update(track=s.track,playlist=s.queue)
  if room['automatic'] and s.autotime:result['autoLeft']=max(0,int(s.autotime-s.now()+.99))
  if host:
   if s.phase=='lobby':result.update(packs=festival.packs,history=festival.past,editable=[*material,'quiz'])
   result['urls']=urls
   result['networks']=[door.caption for door in doors]
   result['sharedSlot']=shared_slot
   if s.phase in ('end','lobby'):result.update(chart=festival.chart,saved=festival.saved)
  if s.phase=='end':result['credits']=s.credits
  if not host and key not in seats:return result
  if s.config['mode']=='bluff':result['storyBluff']=s.config['topic'] in (MIX,*boxes)
  if s.phase=='brief':return result
  if s.phase=='lobby' and result['remote']:
   result.update(packs={'quiz':{'length':len(festival.packs.get('quiz',[]))}},urls=[])
  if s.phase=='lobby' and (host or result['remote']):result.update(subtopics=section_counts,oddThemes=list(boxes),themes=list(shelves),popular=list(collection),bluffTopics=bluff_topics,counts={name:len(deck) for name,deck in {**shelves,**boxes}.items()})
  if s.phase=='lobby' and (host or result['remote']) and night_movies(room) and room['mode'] in ('quiz','smart'):
   extra=night_movies(room)
   result['themes'].append(extra)
   result['popular'].insert(0,extra)
   result['counts'][extra]=30
  if s.phase=='lobby' and (host or result['remote']):result.update(categories=catalogue(room['adult'],room['friends']))
  if s.phase=='event':
   result['panel']=s.panel(key)
   if not host and s.kind=='cipher' and 'logs' in result['panel']:
    sheet=result['panel']
    sheet['personalLog']=sheet.pop('logs')[s.order.index(key)]
    sheet.pop('codes',None)
   if s.stagecard['action']=='nameSong' and key in seats:result['musicStatus']=s.marks.get(key,{})
   if s.stagecard['action']=='slither':result['serpent']=s.ring.frame()
   if s.stagecard['action'] =='trigger':result['rush']=s.live_arcade()
   if s.stagecard['action']=='duel':
    result.update(duel=[sum(side==v for v in s.moves.values()) for side in (0,1)],side=s.moves.get(key))
   if request.json.get('stamp')==s.stamp and not request.json.get('restore') and request.json.get('panel'):result['panel']=None
  if s.phase not in ('lobby','end','interval') and s.kind in minds:result.update(s.public_question(key))
  if s.phase in ('meaning','exact','prize'):
   album=s.books[s.turn]
   result.update(full=True,vote=s.ballots.get(key),verdict=s.verdict)
   if s.phase=='prize':
    result.update(pages=[dict(who=p['who'],pic=p['pic'],index=i) for i,p in enumerate(album) if p['pic']],votes=list(s.ballots.values()))
   else:
    result.update(words=[dict(who=p['who'],line=p['line']) for p in (album[0],album[-1])],votes=[None]*len(s.ballots))
   if s.phase!='exact':result.update(skip=s.ready() or s.phase=='prize' and s.unlimited,eligible=len(s.voters()))
  if s.phase=='show':
   result.update(pages=s.books[s.turn][:s.reveal],full=s.reveal==s.size,vote=s.ballots.get(key),votes=list(s.ballots.values()))
  if s.phase=='end' and s.kind in ('phone','comic'):
   result['titles']=[b[0]['line'] for b in s.books]
   if s.kind=='phone':result.update(decisions=s.decisions)
  if s.phase=='review':result.update(pages=s.outcome,goal=s.goal)
  if s.phase in ('pick','live'):
   result.update(artist=seats[s.artist]['name'],feed=s.feed)
   if s.phase=='live':
    result.update(pic=s.entry(s.artist)['pic'],hint=re.sub(r'\w','•',s.goal))
    if key==s.artist:result['goal']=s.goal
  if key in seats:
   if s.phase=='story' and s.starts[key]:result.update(opening=s.starts[key])
   result.update(done=key in s.done,hand=s.hands.get(key,[]) if s.phase!='live' else [])
   if s.phase in ('draw','guess'):
    if s.kind=='bot':result['goal']=s.goal
    elif s.kind=='comic':result['prior']=s.book(key)
    elif s.turn:
     field='pic' if s.phase=='guess' else 'line'
     result['prior']=[{field:s.book(key)[-1][field]}]
   if key in s.drafts and request.json.get('restore'):result['draft']=s.drafts[key]
  if request.json.get('stamp')==s.stamp and not request.json.get('restore'):
   if 'prior' in result:result['prior']=None
   if 'pages' in result and len(result['pages'])==request.json.get('shown'):result['pages']=None
  return result

table=Table()
@app.before_request
def lan_only():
 visitor=ipaddress.ip_address(request.remote_addr)
 if not visitor.is_private:
  channel=request.environ.get('werkzeug.socket')
  destination=channel.getsockname()[0] if channel else None
  if not any(d.accepts(visitor,destination) for d in doors):abort(403)
 if request.headers.get('Sec-Fetch-Site')=='cross-site' and request.method=='POST':abort(403)

@app.get('/howto.js')
def how_to():return send_file(home/'howto.js',max_age=0)
@app.get('/evening.js')
def extras_ui():return send_file(home/'evening.js',max_age=0)
@app.get('/avatars.js')
def avatar_client():return send_file(home/'avatars.js',max_age=0)
@app.get('/booth/<code>')
def booth(code):
 if code=='control.js':return send_file(home/'booth.js',max_age=0)
 if code=='studio.js':return send_file(home/'studio.js',max_age=0)
 if code!='preview' and (not re.fullmatch('[a-f0-9]{16}',code) or code+'.mp3' not in studio.NameToInfo):abort(404)
 if request.remote_addr!='127.0.0.1' or request.args.get('builtIn') or globals().get('room_archive'):
  if code=='preview':abort(403)
  return send_file(io.BytesIO(studio.read(code+'.mp3')),mimetype='audio/mpeg',max_age=0)
 folder=Path(sys.executable).parent if getattr(sys,'frozen',False) else home.parent
 custom=folder/'Голос'/('Проба.mp3' if code=='preview' else code+'.mp3')
 if custom.is_file() and 512<custom.stat().st_size<10000000:
  return send_file(custom,mimetype='audio/mpeg',max_age=0)
 if code=='preview':abort(404)
 return send_file(io.BytesIO(studio.read(code+'.mp3')),mimetype='audio/mpeg',max_age=0)
@app.get('/spotlight.js')
def club_client():return send_file(home/'spotlight.js',max_age=0)
@app.get('/listen/<clip>')
def listen(clip):
 if request.remote_addr!='127.0.0.1':abort(403)
 return room_clip(clip)
def room_clip(clip):
 with lock:
  if table.phase!='event' or table.kind!='jukebox' or table.stagecard.get('clip')!=clip:abort(404)
  track,title=table.trackfile,table.composition
 if track:
  if not track.is_file() or track.is_symlink():abort(404)
  return send_file(track,download_name='clip'+track.suffix,max_age=0)
 return send_file(io.BytesIO(synth(title)),mimetype='audio/wav',max_age=0)
@app.get('/masks.js')
def masks_client():return send_file(home/'masks.js',max_age=0)
@app.get('/midnight.js')
def evening_client():return send_file(home/'midnight.js',max_age=0)
@app.get('/menagerie.webp')
def guardians():return send_file(home/'menagerie.webp',max_age=86400)
@app.get('/arcade.js')
def arcade_client():return send_file(home/'arcade.js',max_age=0)
@app.get('/pairs.js')
def pair_client():return send_file(home/'pairs.js',max_age=0)
@app.get('/more.js')
def client():
 return send_file(home/'more.js',max_age=0)
@app.get('/dreams/<int:sheet>')
def dream_sheet(sheet):
 if sheet>=4:abort(404)
 return send_file(home/f'dreams{sheet}.webp',max_age=86400)
@app.get('/stickers.webp')
def stickers():return send_file(home/'stickers.webp')
@app.get('/badge.png')
def badge():return send_file(home/'badge.png')
@app.get('/favicon.ico')
def icon():return send_file(home/'party.ico',mimetype='image/x-icon')
@app.get('/')
def lobby():
 page=send_file(home/'index.html')
 page.headers['Cache-Control']='no-store'
 return page
@app.get('/qr/<int:slot>')
def qr(slot):
 if slot>=len(urls):abort(404)
 img=io.BytesIO();qrcode.make(urls[slot],border=4,box_size=16).save(img,format='PNG');img.seek(0)
 return send_file(img,mimetype='image/png',max_age=0)
@app.post('/play')
def play():
 data=request.get_json()
 return play_packet(data,request.remote_addr=='127.0.0.1' and data.get('host')==master)
def play_packet(data,host):
 global table,shared_slot,common_voice
 key=str(data.get('key',''))
 action=data.get('action')
 with lock:
  if host and type(data.get('commonVoice')) is bool:common_voice=data['commonVoice']
  table.tick()
  if key in seats:
   seat=seats[key]
   if clock()-seat['seen']>10:seat.pop('rtt',None)
   seat['seen']=clock()
   sample_ms=data.get('rtt')
   if type(sample_ms) is int and 0<=sample_ms<=9000:
    seat['rtt']=(seat.get('rtt',sample_ms)*2+sample_ms)/3
  if action=='gallery' and (host or key in seats):
   offset=data.get('offset',0)
   return party_roll.chapter(offset if type(offset)==int and offset>=0 else 0)
  if action=='react' and key in seats and room['reactions']:party_roll.react(seats[key],data.get('code'))
  if action=='update' and host and table.phase=='lobby':updates.install()
  if action=='checkVersion' and host and table.phase=='lobby':updates.check()
  if action=='start' and updates.busy:return dict(error='Идёт установка обновления')
  if action=='join' and key not in seats:
   name=' '.join(str(data.get('name','')).split())[:18]
   if table.phase!='lobby':return dict(error='Игра уже идёт. Дождитесь лобби.')
   if len(seats)>=16:return dict(error='Все места заняты')
   if not re.fullmatch('[a-f0-9]{32}',key) or not name or any(p['name'].lower()==name.lower() for p in seats.values()):return dict(error='Выберите другое имя')
   seats[key]=dict(name=name,face=int(data.get('face',0))%58,seen=clock())
   festival.identify(key,name,seats[key]['face'],str(data.get('previousName') or '')[:18].strip())
  if action=='leave' and table.phase=='lobby':seats.pop(key,None)
  if host and action=='shareNetwork' and table.phase=='lobby' and data.get('url') in urls:
   shared_slot=urls.index(data['url'])
  if host and action=='director' and table.phase=='lobby':
   target=data.get('name')
   if target is not None and not any(p['name']==target for p in seats.values()):return dict(error='Игрок вышел из лобби')
   for p in seats.values():p['director']=p['name']==target
  remote=bool(seats.get(key,{}).get('director'))
  control=host or remote
  if control and action=='reset' and data.get('stamp')==table.stamp:table=Table()
  elif host and action=='reset' and 'stamp' not in data:table=Table()
  if control and table.phase=='lobby':
   if host and action=='pack':
    tag=data.get('tag')
    if tag not in [*material,'quiz']:return dict(error='Выберите режим')
    pack=list(dict.fromkeys(' '.join(t.split()) for t in str(data.get('text','')).splitlines() if t.strip()))
    if len(pack)>500 or any(len(t)>180 for t in pack):return dict(error='Максимум 500 строк по 180 символов')
    fields=5 if tag=='tribe' else 2 if tag in ('near','crew','crewArt') else 0
    if fields and any(len(set(v.strip().casefold() for v in row.split(',') if v.strip()))!=fields or len(row.split(','))!=fields for row in pack):return dict(error=f'В каждой строке нужно {fields} разных частей через запятую')
    if tag=='quiz':
     for row in pack:
      bits=[part.strip().casefold() for part in row.split('|')]
      if len(bits)!=5 or not all(bits) or len(set(bits[1:]))!=4:return dict(error='Нужны вопрос и 4 разных ответа через |')
     if not pack and room['topic']=='Свои вопросы':room['topic']='Все темы'
    festival.store_pack(tag,pack)
    if tag=='quiz' and pack:room.update(mode='quiz',topic='Свои вопросы',subtopic='',count=min(len(pack),10))
   if host and action=='kick':
    for k in list(seats):
     if seats[k]['name']==data.get('name'):del seats[k]
   if action in ('settings','start'):
    edits=data['room']
    if host and type(edits.get('adult'))==bool:room['adult']=edits['adult']
    if host and isinstance(edits.get('friends'),bool):room['friends']=edits['friends']
    if room['adult']:room['friends']=False
    if room['topic'] in ('Кино 18+','Кино для друзей') and room['topic']!=night_movies(room):room['topic']='Все темы'
    allowed=catalogue(room['adult'],room['friends'])
    selection=edits.get('flavours',room['flavours'])
    if isinstance(selection,dict):
     room['flavours']={m:label for m,label in selection.items() if label in allowed.get(m,[])}
    if room['maskTopic'] not in (*mask_topics,extra_shelf(room)):room['maskTopic']=mask_topics[0]
    for prop in room:
     if prop in ('adult','friends','flavours'):continue
     if prop not in edits:continue
     val=edits.get(prop)
     if prop=='region':
      if val in ('all','world','home'):room[prop]=val
      continue
     if prop=='playlist' and isinstance(val,list):
      room[prop]=list(dict.fromkeys(k for k in val if isinstance(k,str) and k in minimum and k!='party'))[:12]
     elif prop=='maskTopic':room[prop]=val if val in mask_topics or val and val==extra_shelf(room) else room[prop]
     elif prop=='maskCap':room[prop]=val if val in (5,10,15) and type(val)==int else room[prop]
     elif prop=='mode' and val in minimum:room[prop]=val
     elif prop=='topic' and val=='Свои вопросы' and festival.packs.get('quiz'):room[prop]=val
     elif prop=='topic' and val and val==night_movies(room) and room['mode']=='quiz':room[prop]=val
     elif prop=='topic' and val in ['Все темы','Поп-микс',MIX,*boxes,*shelves]:room[prop]=val
     elif prop=='count':room[prop]=max(1,min(30 if edits.get('mode',room['mode']) in ('quiz','badtake') else 20,int(val or 10)))
     elif prop=='heat':room[prop]=max(1,min(5,int(val or 3)))
     elif type(room[prop])==bool:room[prop]=bool(val)
     elif type(val)==int:room[prop]=max(1,min(30 if edits.get('mode',room['mode'])=='jukebox' else 10,val)) if prop=='rounds' else max(10,min(300,val))
    tag=edits.get('subtopic','')
    lengths=section_counts.get(room['topic'],{}) if room['mode']=='quiz' else {}
    room['subtopic']=tag if isinstance(tag,str) and tag in lengths else ''
    if room['subtopic']:room['count']=min(room['count'],lengths[tag])
    if room['mode']=='bluff':
     if room['topic'] in boxes:room['count']=min(room['count'],len(boxes[room['topic']]))
    elif room['topic'] in (MIX,*boxes):room['topic']='Все темы'
    if room['mode']=='quiz' and room['topic']=='Свои вопросы':room['count']=min(room['count'],len(festival.packs['quiz']))
    if action=='start':
     chosen=room['playlist'] if room['mode']=='party' else [room['mode']]
     if 'jukebox' in chosen and room['flavours'].get('jukebox')==library and room['songInput'] and not records(room):
      return dict(error='Добавьте хотя бы одну песню в папку «Музыка» рядом с EXE.')
     if 'jukebox' in chosen and not room['songInput'] and room['flavours'].get('jukebox')==library and len(records(room))<4:
      return dict(error='Положите в папку «Музыка» рядом с игрой хотя бы 4 аудиофайла с разными названиями.')
     if len(seats)>4 and any(m in duets for m in chosen):return dict(error='В этом режиме участвуют от 2 до 4 игроков')
     if len(seats)<minimum[room['mode']]:return dict(error='Недостаточно игроков')
     if room['mode']=='party' and (len(room['playlist'])<2 or any(minimum[m]>len(seats) for m in room['playlist'])):return dict(error='Выберите минимум две игры и проверьте число участников')
     table=Table();table.begin()
  current=data.get('stamp')==table.stamp
  if current and control and action in ('pause','resume'):table.hold(action=='pause')
  if current and table.held is None:
   if host and action=='listen' and table.phase=='event' and table.kind=='jukebox' and table.stagecard['action']=='wait':table.cue()
   if control and action=='auto':
    room['automatic']=not room['automatic']
    table.config['automatic']=room['automatic']
    table.autotime=table.now()+10 if table.autotime else 0
   if control and action=='next':table.advance()
   if key in seats and action=='submit':
    issue=table.play(key,data)
    if issue:return dict(error=issue)
   if action=='album' and table.phase=='prize' and (host or key in seats):return dict(album=table.books[table.turn])
   if action=='album' and (host or key in seats) and table.phase=='end' and table.kind in ('phone','comic') and type(data.get('index'))==int and 0<=data['index']<len(table.books):return dict(album=table.books[data['index']])
  snapshot=table.view(key,host)
  if key in seats:snapshot['commonVoice']=common_voice
  if urls and not host and table.phase=='lobby':
   portal=request.host_url.rstrip('/')
   door=urls.index(portal) if portal in urls else shared_slot
   snapshot['invite']=dict(url=urls[door],image='/qr/'+str(door))
  return snapshot

if __name__=='__main__':
 logging.getLogger('werkzeug').setLevel(logging.ERROR)
 port=int(os.getenv('PARTY_PORT','8787'))
 from lan_seats import invitations
 doors=invitations(os.getenv('SHALOPUTY_IP'))
 probe=socket.socket()
 while True:
  try:
   probe.bind(('0.0.0.0',port))
   break
  except OSError:
   port+=1
   if port>8999:raise
 probe.close()
 urls=[f'http://{door.address}:{port}' for door in doors]
 local=f'http://127.0.0.1:{port}/#{master}'
 server=make_server('0.0.0.0',port,app,threaded=True)
 print('SHALOPUTY  |  Admin:',local,'\nWi-Fi:',*urls,'\nKeep this window open. Ctrl+C to stop.',flush=True)
 if not os.getenv('PARTY_TEST'):
  updates.boot(server)
  webbrowser.open(local)
 elif os.getenv('SHALOPUTY_READY'):updates.confirm()
 server.serve_forever()



