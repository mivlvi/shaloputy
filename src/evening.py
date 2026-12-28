from collections import Counter, deque
from random import choice
from time import monotonic
from tempfile import TemporaryFile
import json

class Scrapbook:
    def __init__(self):
        self.spool=TemporaryFile()
        self.index=[]
        self.champions=set()
        self.cheers=deque(maxlen=12)
        self.serial=0
        self.bytes=0
        self.full=False

    def append(self,mode,who,line,pic=''):
        raw=json.dumps(dict(mode=mode,who=who,line=line,pic=pic),ensure_ascii=False).encode()
        if self.bytes+len(raw)>512*1024*1024:
            self.full=True
            return
        try:
            self.spool.seek(self.bytes)
            self.spool.write(raw)
            self.spool.flush()
        except OSError:
            self.full=True
            return
        self.index.append((self.bytes,len(raw)))
        self.bytes+=len(raw)

    def chapter(self,offset):
        start=max(0,len(self.index)-offset)
        cards=[]
        for pos,size in reversed(self.index[max(0,start-6):start]):
            self.spool.seek(pos)
            cards.append(json.loads(self.spool.read(size)))
        return dict(cards=cards,total=len(self.index))

    def seal(self,s,seats):
        if s.kind in ('phone','comic'):
            for group in s.books:
                for p in group:
                    s.snapshots.append(dict(p,line=p.get('line') or group[0]['line']))
        for frame in s.snapshots:
            if frame.get('pic'):
                self.append(s.kind,frame['who'],frame.get('line',''),frame['pic'])
        s.snapshots.clear()
        ranking=sorted(s.points,key=s.points.get,reverse=True)
        self.append(s.kind,'Итоги партии',' · '.join(f"{seats[k]['name']} {s.points[k]}" for k in ranking))
        if not s.queue:
            self.crown(s.points)

    def crown(self,points):
        high=max(points.values(),default=0)
        if high>0:self.champions={k for k in points if points[k]==high}

    def react(self,seat,code):
        now=monotonic()
        if type(code)!=int or not 0<=code<6 or now-seat.get('cheered',-10)<3:return
        seat['cheered']=now
        self.serial+=1
        self.cheers.append((self.serial,code,now))

    def recent(self):
        return [(n,code) for n,code,when in self.cheers if monotonic()-when<2.8]

def trophy(pages,ballots,seats):
    counts=Counter(ballots.values())
    backed={i for k,i in ballots.items() if seats[k]['name']!=pages[i]['who']}
    for i,n in counts.items():pages[i]['stars']=n
    if not backed:return None
    tied=[i for i in backed if counts[i]==max(counts[j] for j in backed)]
    if len(ballots)<len(seats) and len(tied)>1:return choice(tied)
    if len(tied)>1:
        others=Counter(i for k,i in ballots.items() if seats[k]['name']!=pages[i]['who'])
        tied=[i for i in tied if others[i]==max(others[j] for j in tied)]
    return choice(tied)

def waiting(s):
    if s.phase=='event':
        if s.stagecard['action'] in ('wait','reveal','slither','flash','brace','trigger'):return set()
        return s.active-s.done-({s.actor} if s.stagecard['action']=='mimeword' else set())
    if s.phase in ('meaning','prize'):return s.voters()-s.ballots.keys()
    if s.phase=='live':return set(s.order)-s.done-{s.artist}
    if s.phase=='pick':return {s.artist}
    if s.phase in ('draw','guess','story','invent','gap','topic','stake','question','detect','bluff','judge'):
        return set(s.order)-s.done
    return set()
