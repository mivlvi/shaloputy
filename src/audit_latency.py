import os
os.environ['PARTY_TEST']='yes'
import party

client=party.app.test_client()
def visit(actor='',action='',**fields):
    packet=dict(host='' if actor else party.master,key=actor,action=action,stamp=party.table.stamp,**fields)
    room=client.post('/play',json=packet).get_json()
    assert 'error' not in room
    return room

first,second='a'*32,'b'*32
visit(first,'join',name='Раз')
visit(second,'join',name='Два')
assert 'pings' not in visit(first,rtt=75)
assert 'pings' not in visit(second,rtt=210)
assert 'pings' not in visit('c'*32)
assert visit()['pings']==[75,210]
visit(action='director',name='Два')
for malformed in (True,'5',-1,9001,None):
    assert visit(second,rtt=malformed)['pings']==[75,210]
visit(first,rtt=45)
assert visit(second)['pings']==[65,210]
visit(action='director',name='Раз')
assert 'pings' not in visit(second)
visit(action='start',room=dict(party.room,mode='coil'))
assert visit(first)['pings']==[65,210] and 'pings' not in visit(second)
party.seats[second]['seen']-=15
assert visit()['pings']==[65,None]
visit(second,rtt=22)
assert visit()['pings']==[65,22]
print('Admin-only latency, role transfer, invalid data and reconnect passed')
