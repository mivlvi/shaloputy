import os
os.environ['PARTY_TEST']='yes'
import party
from lan_seats import _adapter
from types import SimpleNamespace

web=party.app.test_client()
party.doors=[
 _adapter('Hamachi','25.18.2.3','255.0.0.0'),
 _adapter('Radmin VPN','26.15.3.8','255.0.0.0'),
 _adapter('ZeroTier One [friends]','10.11.12.13','255.255.255.0'),
 _adapter('ztabcdefg','100.88.10.1','255.255.255.0')]
party.urls=['http://'+d.address+':8787' for d in party.doors]
assert _adapter('Ethernet','25.18.2.3','255.0.0.0') is None

def arrive(source,slot,**payload):
 dest=party.doors[slot].address
 channel=SimpleNamespace(getsockname=lambda:(dest,8787))
 return web.post('/play',json=payload,base_url=party.urls[slot],environ_overrides={'REMOTE_ADDR':source,'werkzeug.socket':channel})

for idx,source in enumerate(('25.19.0.1','26.30.0.2','10.11.12.2','100.88.10.4')):
 result=arrive(source,idx,host=party.master,action='shareNetwork',url=party.urls[2])
 assert result.status_code==200
 view=result.get_json()
 assert not view['host'] and 'networks' not in view and 'urls' not in view
 assert view['invite']==dict(url=party.urls[idx],image='/qr/'+str(idx))
 assert not party.shared_slot
assert arrive('25.19.0.1',1).status_code==403
assert arrive('26.30.0.2',0).status_code==403
assert arrive('100.88.11.5',3).status_code==403
assert arrive('8.8.8.8',2).status_code==403
local=web.post('/play',json=dict(host=party.master,action='shareNetwork',url=party.urls[1])).get_json()
assert local['sharedSlot']==1
assert web.post('/play',json={}).get_json()['invite']['url']==party.urls[1]
print('VPN adapter selection, guest links and admin separation passed')
