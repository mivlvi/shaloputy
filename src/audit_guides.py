import os,json
os.environ['PARTY_TEST']='yes'
import party as app

bench=app.app.test_client()
script=bench.get('/howto.js').get_data(as_text=True)
takes=json.JSONDecoder().raw_decode(script.split('const guideSpeech = ',1)[1])[0]
assert set(takes)==set(app.minimum)
def knock(who='',verb='state',**extra):
    packet=dict(host='' if who else app.master,key=who,action=verb,stamp=app.table.stamp,**extra)
    report=bench.post('/play',json=packet).get_json()
    assert report and 'error' not in report, (verb,report and report.get('error'))
    return report
crowd=[letter*32 for letter in 'abcd']
for seat,who in enumerate(crowd):knock(who,'join',name='Guest'+str(seat),face=57-seat)
assert [guest["face"] for guest in knock()["players"]]==[57,56,55,54]
knock(verb='director',name='Guest1')
knock(commonVoice=False)
assert knock(crowd[1],commonVoice=True)['commonVoice'] is False
knock(commonVoice=True)
assert knock(crowd[2])['commonVoice'] is True
def from_phone(resource):
    return bench.get(resource,environ_base={'REMOTE_ADDR':'192.168.1.12'})
for script_name in ('control.js','studio.js'):
    assert from_phone('/booth/'+script_name).status_code==200
assert from_phone('/booth/preview').status_code==403
assert from_phone('/listen/preview').status_code==403
assert from_phone('/booth/unknown').status_code==404
for title,(voice,phrase) in takes.items():
    assert from_phone('/booth/'+voice).data==app.studio.read(voice+'.mp3')
    record=bench.get('/booth/'+voice)
    assert record.status_code==200 and len(record.data)>2000 and phrase,title
    settings=dict(app.room,mode=title,explain=True,automatic=True,playlist=['quiz','phone'],flavours={})
    front=knock(verb='start',room=settings)
    for leg in (['party','quiz'] if title=='party' else [title]):
        assert front['phase']=='brief' and front['room']['mode']==leg,title
        assert not app.table.deadline and not app.table.autotime
        assert knock(crowd[2],'next')['stamp']==front['stamp']
        assert knock(crowd[2],'submit',line='Oops')['phase']=='brief' and not app.table.done
        front=knock(crowd[1],'next')
    assert front['phase'] not in ('brief','lobby'),title
    knock(verb='reset')
assert knock(verb='start',room=dict(app.room,mode='phone',explain=False))['phase']!='brief'
print(len(takes),'guides, recordings and launches OK')
