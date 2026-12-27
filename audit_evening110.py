import os
os.environ['PARTY_TEST']='yes'
import base64,io,tempfile,zipfile,hashlib
from pathlib import Path
from unittest.mock import patch
from PIL import Image
import party as app
from misheard import cinema_cards,abroad,local
from evening import trophy
import patches

assert len(abroad.splitlines())==100 and len(local.splitlines())==30
assert len({v[0] for v in cinema_cards})==len({v[2] for v in cinema_cards})==130
stream=io.BytesIO()
Image.new('RGB',(800,560),'orange').save(stream,'PNG')
photo='data:image/png;base64,'+base64.b64encode(stream.getvalue()).decode()
web=app.app.test_client()
def post(key='',action='',**payload):
    res=web.post('/play',json=dict(host='' if key else app.master,key=key,action=action,stamp=app.table.stamp,**payload))
    assert res.status_code==200
    view=res.get_json()
    assert 'error' not in view,view.get('error')
    return view
keys=[c*32 for c in 'abcd']
for i,k in enumerate(keys):post(k,'join',name='Гость'+str(i),face=28+i)
for kind in ('witness','hearing','scramble','badtake','phone'):
    start=post(action='start',room=dict(app.room,mode=kind,count=3,rounds=1,untimed=True,region='home'))
    assert start['phase']!='lobby'
    for _ in range(60):
        s=app.table
        if s.phase=='end':break
        if s.phase=='exact' or s.phase=='event' and s.stagecard['action']=='reveal':
            post(action='next')
            continue
        assert not s.deadline,(kind,s.phase)
        stamp=s.stamp
        for k in keys:
            if app.table.stamp!=stamp:break
            view=post(k)
            if s.phase=='event':
                x=view['panel']
                if not x['participate']:continue
                if x['action']=='choose':
                    vote=next(i for i in range(len(x['picks'])) if i not in x.get('blocked',[]))
                    post(k,'submit',vote=vote)
                elif x['action']=='say':post(k,'submit',line='Усы и очки',finish=True)
                else:post(k,'submit',pic=photo,finish=True)
            elif s.phase in ('draw','guess'):post(k,'submit',pic=photo if s.phase=='draw' else '',line='Сом',finish=True)
            elif s.phase=='meaning':post(k,'submit',match=True)
            elif s.phase=='prize':post(k,'submit',vote=0)
        assert s.stamp!=stamp,(kind,s.phase)
    assert app.table.phase=='end',kind
    if kind=='phone':assert sum(app.table.points.values())==4
    for k in keys:assert post(k,'gallery')['cards']
    print(kind,'done',post()['gallery'])
    post(action='reset')
pages=[{'who':'Гость0'},{'who':'Гость1'}]
assert trophy(pages,{keys[0]:0,keys[1]:1},app.seats) is None
assert trophy(pages,{keys[0]:0,keys[2]:0},app.seats)==0
assert post(keys[0],'react',code=1)['cheers']
assert not post(action='settings',room=dict(app.room,reactions=False))['cheers']
assert 'cards' not in web.post('/play',json={'action':'gallery'}).get_json()
assert all(p['crown'] for p in post()['players'])
with tempfile.TemporaryDirectory() as work:
    place=Path(work)
    zipped=io.BytesIO()
    with zipfile.ZipFile(zipped,'w') as bundle:
        bundle.writestr('Шалопуты/'+patches.GAME,b'test app')
        bundle.writestr('Шалопуты/Данные/results.sqlite',b'do not extract')
    archive=zipped.getvalue()
    url=patches.BASE+'v9.1.1/'+patches._asset()
    def mock_stream(*a,**kw):
        file=io.BytesIO(archive)
        file.url=url
        return file
    metadata=dict(tag_name='v9.1.1',assets=[dict(name=patches._asset(),browser_download_url=url,digest='sha256:'+hashlib.sha256(archive).hexdigest())])
    with patch('urllib.request.urlopen',mock_stream):
        assert patches._fetch(patches._offer(metadata),place).read_bytes()==b'test app'
        assert not (place/'Данные').exists()
        (place/'release').unlink()
        try:patches._fetch(('',url,'0'*64),place)
        except ValueError:pass
        else:raise AssertionError('digest')
print('Awards, album, reactions and package integrity passed')
