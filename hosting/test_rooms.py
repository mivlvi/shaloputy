import atexit
import os
import secrets
from tempfile import TemporaryDirectory
import unittest

scratch=TemporaryDirectory()
credential=secrets.token_urlsafe(27)
os.environ.update(ROOM_DATA=scratch.name,ADMIN_PASSWORD=credential,PUBLIC_URL='http://localhost',
                  PUBLIC_ROOMS='0',MAX_ROOMS='3')
import server

server.web.testing=True
atexit.register(server.ledger.close)
atexit.register(server.assets.festival.archive.close)
atexit.register(server.assets.party_roll.spool.close)
atexit.register(server.assets.studio.close)

def browser():
    client=server.web.test_client()
    assert client.get('/').status_code==200
    return client

def form(client,route,**fields):
    with client.session_transaction() as state:
        fields['csrf']=state['csrf']
    return client.post(route,data=fields,headers={'Origin':'http://localhost'})

class Rooms(unittest.TestCase):
    def setUp(self):
        self.desk=browser()
        self.assertEqual(form(self.desk,'/admin',password=credential).status_code,303)

    def tearDown(self):
        for row in server.ledger.execute('SELECT code FROM rooms').fetchall():
            server.discard(row['code'])
        server.fails.clear()
        server.public=False

    def new(self,**params):
        opened=form(self.desk,'/new',**params)
        self.assertEqual(opened.status_code,303)
        return opened.location.removesuffix('host')

    def test_privacy(self):
        guest=browser()
        self.assertEqual(form(guest,'/new').status_code,403)
        self.assertEqual(self.desk.post('/new').status_code,403)
        pin=secrets.token_hex(4)
        path=self.new(pin=pin)
        self.assertEqual(guest.post(path+'play',json={}).status_code,401)
        self.assertEqual(guest.get(path+'qr/0').status_code,403)
        self.assertEqual(form(guest,path,pin=pin).status_code,303)
        self.assertEqual(guest.get(path+'host').status_code,403)
        self.assertEqual(guest.post(path+'play',json={'host':'host'}).status_code,403)
        self.assertEqual(guest.get(path+'listen/song').status_code,403)
        self.assertEqual(guest.get('/booth/preview').status_code,403)
        self.assertEqual(guest.post(path+'play',json={'action':'update'}).status_code,403)
        self.assertEqual(form(guest,path+'close').status_code,403)
        self.assertEqual(form(self.desk,path+'close').status_code,303)
        self.assertEqual(guest.get(path).status_code,410)

    def test_instances(self):
        left,right=self.new(),self.new()
        guest=browser()
        for path in (left,right):
            seat=guest.post(path+'play',json=dict(action='join',name='Капитан')).get_json()
            self.assertEqual(seat['invite']['url'],server.origin+path)
            self.assertEqual(seat['invite']['image'],path+'qr/0')
            self.assertEqual(len(seat['players']),1)
        for label in ('А','Б','В'):
            browser().post(left+'play',json=dict(action='join',name=label))
        def command(path,action='',**fields):
            return self.desk.post(path+'play',json=dict(host=True,action=action,**fields)).get_json()
        for mode in server.assets.minimum:
            config=dict(command(left)['room'],mode=mode,explain=True,playlist=['quiz','phone'])
            first=command(left,'start',room=config)
            self.assertEqual(first.get('phase'),'brief',mode)
            opening=command(left,'next',stamp=first['stamp'])
            if mode=='party':
                opening=command(left,'next',stamp=opening['stamp'])
            self.assertNotEqual(opening['phase'],'brief',mode)
            self.assertEqual(command(right)['phase'],'lobby')
            self.assertEqual(len(command(right)['players']),1)
            command(left,'reset')
        command(left,'pack',tag='quiz',text='Сколько будет два плюс два?|4|5|6|7')
        self.assertFalse(command(right)['packs'].get('quiz'))
        self.assertTrue(command(left)['packs']['quiz'])

    def test_creation_policy(self):
        server.public=True
        guest=browser()
        link=form(guest,'/new').location
        with guest.get(link) as opened:
            self.assertEqual(opened.status_code,200)
        self.assertEqual(browser().get(link).status_code,403)
        self.new()
        self.new()
        self.assertIn('нет свободных комнат',form(guest,'/new').get_data(as_text=True))
        server.ledger.execute('UPDATE rooms SET touched=0')
        server.sweep()
        self.assertEqual(guest.get(link).status_code,410)

if __name__=='__main__':
    unittest.main()
