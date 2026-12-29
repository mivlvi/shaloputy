"""One threaded WSGI server, one isolated game module per active room."""
import hmac
import importlib.util
import os
import re
import secrets
import sqlite3
import sys
import threading
import time
from collections import defaultdict, deque
from datetime import timedelta
from pathlib import Path
from urllib.parse import urlsplit

from flask import Flask, abort, redirect, render_template, request, session
from werkzeug.security import check_password_hash, generate_password_hash

SOURCE = Path(__file__).resolve().parents[1] / 'src'
sys.path.insert(0, str(SOURCE))
storage = Path(os.environ.get('ROOM_DATA', 'room-data')).resolve()
storage.mkdir(mode=0o700, parents=True, exist_ok=True)
origin = os.environ.get('PUBLIC_URL', 'http://127.0.0.1:8790').rstrip('/')
site = urlsplit(origin)
if not site.hostname or site.path or site.query or site.fragment or site.username or not (
    site.scheme == 'https' or site.scheme == 'http' and site.hostname in ('localhost','127.0.0.1')
):
    raise ValueError('PUBLIC_URL must be an HTTPS origin or local HTTP address')
password = os.environ.pop('ADMIN_PASSWORD', '')
if len(password) < 16:
    raise ValueError('Set ADMIN_PASSWORD to at least 16 characters')
ceiling = max(1, min(64, int(os.getenv('MAX_ROOMS', '6'))))
lifetime = max(1, int(os.getenv('IDLE_HOURS', '24'))) * 3600
public = os.getenv('PUBLIC_ROOMS', '0') == '1'
web = Flask(__name__, static_folder=None)
secret = storage / 'session.key'
if not secret.exists():
    with secret.open('xb') as key:
        key.write(secrets.token_bytes(32))
if secret.stat().st_size != 32:
    raise RuntimeError('Invalid session.key')
web.config.update(SECRET_KEY=secret.read_bytes(), SESSION_COOKIE_NAME='shaloputy',
    SESSION_COOKIE_SECURE=site.scheme=='https', SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE='Lax', SESSION_REFRESH_EACH_REQUEST=False,
    PERMANENT_SESSION_LIFETIME=timedelta(days=30), MAX_CONTENT_LENGTH=1600000,
    TRUSTED_HOSTS=[site.hostname,'127.0.0.1'])
ledger = sqlite3.connect(storage/'rooms.sqlite', check_same_thread=False, isolation_level=None)
ledger.row_factory = sqlite3.Row
ledger.execute('''CREATE TABLE IF NOT EXISTS rooms(
    code TEXT PRIMARY KEY, title TEXT, owner TEXT, pin TEXT, touched INTEGER)''')
gate = threading.RLock()
live = {}
fails = defaultdict(deque)
admins = {}
alphabet = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'

def load_game(archive):
    spec = importlib.util.spec_from_file_location('party', SOURCE/'party.py')
    game = importlib.util.module_from_spec(spec)
    game.room_archive = archive
    spec.loader.exec_module(game)
    return game

assets = load_game(':memory:')
for rule in assets.app.url_map.iter_rules():
    if rule.endpoint not in {'lobby', 'play', 'qr', 'listen'}:
        web.add_url_rule(rule.rule, rule.endpoint, assets.app.view_functions[rule.endpoint])

def manager():
    return admins.get(session.get('admin'), 0) > time.time()

def owns(card):
    return manager() or session.get('badge') == card['owner']

def allowed(card):
    return not card['pin'] or owns(card) or card['code'] in session.get('passes', [])

def fetch_card(code):
    with gate:
        card = ledger.execute('SELECT * FROM rooms WHERE code=?',(code,)).fetchone()
        if not card:
            abort(410)
        return card

def discard(code):
    game = live.pop(code, None)
    if game:
        with game.lock:
            game.festival.archive.close()
            game.party_roll.spool.close()
            game.studio.close()
    ledger.execute('DELETE FROM rooms WHERE code=?',(code,))
    (storage/(code+'.sqlite')).unlink(missing_ok=True)

def sweep():
    now = time.time()
    with gate:
        expired = ledger.execute('SELECT code FROM rooms WHERE touched<?',(now-lifetime,)).fetchall()
        for row in expired:
            discard(row['code'])
        for stamp in list(admins):
            if admins[stamp] < now:
                admins.pop(stamp,None)
        for tag in list(fails):
            if not fails[tag] or fails[tag][-1] < now-600:
                del fails[tag]

def housekeeping():
    while True:
        time.sleep(60)
        sweep()

def throttle(kind, limit):
    now = time.time()
    with gate:
        turns = fails[kind,request.remote_addr]
        while turns and turns[0]<now-60:
            turns.popleft()
        if len(turns)>=limit:
            abort(429)
        turns.append(now)

@web.before_request
def guard():
    if request.method=='POST':
        if request.headers.get('Origin') not in (None, origin) or request.headers.get('Sec-Fetch-Site')=='cross-site':
            abort(403)
        if request.endpoint=='move':
            if not request.is_json or not session.get('badge'):
                abort(401)
        elif not session.get('csrf') or request.form.get('csrf') != session['csrf']:
            abort(403)
    elif request.endpoint in {'home','admin','enter','board','present'} and 'badge' not in session:
        session.permanent=True
        session.update(badge=secrets.token_hex(16),csrf=secrets.token_hex(24))

@web.after_request
def headers(response):
    response.headers.update({'X-Content-Type-Options':'nosniff','Referrer-Policy':'same-origin',
        'X-Frame-Options':'DENY','Content-Security-Policy':"frame-ancestors 'none'; base-uri 'none'; form-action 'self'; object-src 'none'"})
    if request.endpoint in {'home','admin','enter','board','present','move','music','invite'}:
        response.headers['Cache-Control']='no-store'
    return response

def page(view='home', warning='', **more):
    cards=[]
    with gate:
        if view in ('home','admin'):
            for row in ledger.execute('SELECT * FROM rooms ORDER BY touched DESC'):
                if not owns(row):
                    continue
                game=live.get(row['code'])
                cards.append(dict(code=row['code'], title=row['title'], locked=bool(row['pin']),
                    count=len(game.seats) if game else 0,
                    state='Лобби' if not game or game.table.phase=='lobby' else
                    'Пауза' if game.table.held is not None else 'Итоги' if game.table.phase=='end' else 'Играют'))
    return render_template('portal.html', view=view, warning=warning, cards=cards, public=public,
        admin=manager(), cap=ceiling, hours=lifetime//3600, **more)

@web.errorhandler(410)
@web.errorhandler(403)
@web.errorhandler(429)
def unavailable(problem):
    if request.is_json:
        return {'error':'Доступ закрыт'},problem.code
    return page('error',{410:'Комната закрыта или срок её действия истёк.',403:'Нет доступа. Вернитесь на главную и войдите заново.',429:'Слишком много попыток. Подождите минуту.'}[problem.code]),problem.code

@web.get('/health')
def health():
    return {'ok':True}

@web.get('/')
def home():
    return page(warning='Комната закрыта или доступ завершён.' if request.args.get('closed') else '')

@web.route('/admin',methods=['GET','POST'])
def admin():
    if request.method=='POST':
        throttle('login',8)
        if not hmac.compare_digest(request.form.get('password','').encode(),password.encode()):
            return page('admin','Неверный пароль'),403
        token=secrets.token_urlsafe(32)
        admins[token]=time.time()+12*3600
        session.update(admin=token,csrf=secrets.token_hex(24))
        return redirect('/admin',303)
    return page('admin')

@web.post('/logout')
def logout():
    admins.pop(session.get('admin'),None)
    session.clear()
    return redirect('/',303)

@web.get('/enter')
def enter():
    code=request.args.get('code','').strip().upper()
    if not re.fullmatch('[A-Z2-9]{6}',code):
        return page(warning='Введите 6 символов кода комнаты.')
    return redirect('/r/'+code+'/')

@web.post('/new')
def create():
    if not (public or manager()):
        abort(403)
    throttle('create',10)
    title=' '.join(request.form.get('title','').split())[:36] or 'Наша вечеринка'
    pin=request.form.get('pin','').strip()
    if pin and not 4<=len(pin)<=64:
        return page(warning='Пароль комнаты должен содержать от 4 до 64 символов.')
    seal=generate_password_hash(pin) if pin else ''
    with gate:
        sweep()
        if ledger.execute('SELECT COUNT(*) FROM rooms').fetchone()[0]>=ceiling:
            return page(warning='На сервере нет свободных комнат. Закройте завершённую партию.')
        code=''.join(secrets.choice(alphabet) for _ in range(6))
        while ledger.execute('SELECT 1 FROM rooms WHERE code=?',(code,)).fetchone():
            code=''.join(secrets.choice(alphabet) for _ in range(6))
        ledger.execute('INSERT INTO rooms VALUES(?,?,?,?,?)',(code,title,session['badge'],seal,int(time.time())))
    return redirect('/r/'+code+'/host',303)

@web.post('/r/<code>/close')
def close(code):
    with gate:
        if not owns(fetch_card(code)):
            abort(403)
        discard(code)
    return redirect('/admin' if manager() else '/',303)

@web.route('/r/<code>/',methods=['GET','POST'])
def board(code):
    card=fetch_card(code)
    if not allowed(card):
        if request.method=='GET':
            return page('password',code=code)
        throttle('password',10)
        if not check_password_hash(card['pin'],request.form.get('pin','')[:64]):
            return page('password','Пароль не подошёл',code=code),403
        session['passes']=(session.get('passes',[])+[code])[-32:]
        return redirect(request.path,303)
    return assets.lobby()

@web.get('/r/<code>/host')
def present(code):
    if not owns(fetch_card(code)):
        abort(403)
    return assets.lobby()

def stage(card):
    code=card['code']
    if code not in live:
        game=load_game(storage/(code+'.sqlite'))
        if not game.festival.saved:
            abort(503)
        game.urls=[origin+'/r/'+code+'/']
        live[code]=game
    now=int(time.time())
    if now-card['touched']>=60:
        ledger.execute('UPDATE rooms SET touched=? WHERE code=?',(now,code))
    return live[code]

@web.get('/r/<code>/qr/0')
def invite(code):
    with gate:
        card=fetch_card(code)
        if not allowed(card):
            abort(403)
        return stage(card).qr(0)

@web.get('/r/<code>/listen/<clip>')
def music(code,clip):
    with gate:
        card=fetch_card(code)
        if not owns(card):
            abort(403)
        return stage(card).room_clip(clip)

@web.post('/r/<code>/play')
def move(code):
    packet=request.get_json()
    if not isinstance(packet,dict) or not isinstance(packet.get('action',''),str):
        abort(400)
    if packet.get('action') in ('update','checkVersion','shareNetwork'):
        abort(403)
    with gate:
        card=fetch_card(code)
        if not allowed(card):
            abort(401)
        host=bool(packet.get('host'))
        if host and not owns(card):
            abort(403)
        game=stage(card)
        packet['key']='' if host else session['badge']
        game.lock.acquire()
    try:
        snapshot=game.play_packet(packet,host)
        snapshot.pop('update',None)
        if snapshot.get('invite'):
            snapshot['invite']['image']='/r/'+code+'/qr/0'
        return web.json.response(snapshot)
    finally:
        game.lock.release()

if __name__=='__main__':
    from waitress import serve
    sweep()
    threading.Thread(target=housekeeping,daemon=True).start()
    serve(web,host=os.getenv('BIND','127.0.0.1'),port=int(os.getenv('PORT','8790')),
          trusted_proxy='127.0.0.1',trusted_proxy_headers={'x-forwarded-for'},
          threads=10,max_request_body_size=1600000,channel_timeout=60)
