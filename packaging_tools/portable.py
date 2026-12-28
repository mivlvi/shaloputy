from importlib.metadata import distribution
from pathlib import Path
import json, os, signal, platform, secrets, shutil, subprocess, sys, tempfile
from urllib.request import build_opener, ProxyHandler, Request

edition = sys.argv[1]
system = platform.system()
apple, windows = system == 'Darwin', system == 'Windows'
machine = 'arm64' if platform.machine().lower() in ('aarch64', 'arm64') else 'x64'
assert edition == ('macOS' if apple else system) + '-' + machine
title = 'Шалопуты'
binary = title + ('.exe' if windows else '')
launch = 'Запустить.command' if apple else binary
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'src'))
os.environ['PARTY_TEST'] = 'yes'
import party

def _notices(folder):
    folder.mkdir()
    packages = 'Flask Werkzeug Jinja2 MarkupSafe itsdangerous click blinker numpy Pillow qrcode'
    for label in (packages + (' colorama psutil' if windows else ' psutil')).split():
        dist = distribution(label)
        found = [part for part in dist.files if part.name.lower().startswith(('license','copying')) and '.dist-info/' in str(part)]
        assert found, label
        for seq, part in enumerate(found):
            shutil.copyfile(dist.locate_file(part), folder / f'{label}-{seq}.txt')
    shutil.copyfile((Path(sys.base_prefix) if windows else Path(os.__file__).parent) / 'LICENSE.txt', folder / 'Python.txt')

def _assemble(folder):
    (folder / 'Данные').mkdir(parents=True)
    (folder / 'Музыка').mkdir()
    shutil.copy2(root / 'dist' / binary, folder / binary)
    if apple:
        command = folder / launch
        command.write_text('#!/bin/sh\ncd "$(dirname "$0")" || exit 1\nexec ./Шалопуты\n', encoding='utf8')
        command.chmod(0o755)
    for leaf in ('LICENSE','Музыка/README.md'):
        shutil.copyfile(root / leaf, folder / leaf)
    for leaf in ('GUIDE.md','THIRD_PARTY.md','CMUdict-LICENSE.txt'):
        shutil.copyfile(root / 'docs' / leaf, folder / leaf)
    for leaf in ('README.md','LICENSE.md'):
        page = (root / leaf).read_text(encoding='utf8')
        (folder / leaf).write_text(page.replace('](docs/', ']('), encoding='utf8')
    _notices(folder / 'licenses')
    start = 'Откройте ' + launch if apple or windows else 'Откройте терминал в этой папке и выполните ./Шалопуты'
    (folder / 'Запуск.txt').write_text(f"""Шалопуты · {edition}

{start}. Оставьте окно сервера открытым.
Если браузер не открылся, скопируйте в него ссылку Admin на этом компьютере.
Нажмите «Играть на этом ПК», чтобы войти игроком в отдельной вкладке.
Гостям отправьте ссылку из лобби или покажите QR-код. Для игры через VPN
подключите сеть до старта сервера и выберите её в списке адресов.
Ссылку Admin оставьте у себя.
Выберите игру и нажмите «Начать игру». Остановить сервер можно сочетанием Ctrl+C.

Для режима «Узнай трек на слух» положите свои песни в папку «Музыка».
Пример имени файла — Северный ветер — Город у моря.mp3
Взрослые темы 18+ по умолчанию выключены. Условия использования см. в LICENSE.md.
https://github.com/mivlvi/shaloputy
""", encoding='utf8')

def _exercise(server):
    admin = server.stdout.readline().decode().strip().split()[-1]
    guest = server.stdout.readline().decode().split()[1]
    assert not guest.startswith('http://127.')
    home, master = admin.split('#')
    open_local = build_opener(ProxyHandler({})).open
    assert 'Шалопуты' in open_local(home, timeout=10).read().decode()
    assert open_local(guest + '/qr/0', timeout=10).read().startswith(b'\x89PNG')
    def send(action='', key='', **props):
        payload = dict(action=action, host='' if key else master, key=key, **props)
        endpoint = guest + '/' if key else home
        with open_local(Request(endpoint+'play', json.dumps(payload).encode(), {'Content-Type':'application/json'}), timeout=10) as reply:
            view = json.load(reply)
        assert 'error' not in view, (action, view.get('error'))
        return view
    defaults = send()['room']
    for mode, minimum in party.minimum.items():
        group = [secrets.token_hex(16) for _ in range(max(minimum, 3 if mode=='party' else 1))]
        for seat, key in enumerate(group):
            send('join', key, name=f'Гость{seat}', face=seat)
        room = dict(defaults, mode=mode, topic='Полный абсурд' if mode=='bluff' else 'Все темы')
        assert send('start', room=room)['phase'] not in ('lobby','end'), mode
        for key in group:
            player = send(key=key)
            assert player['me'] and not player['host']
        send('reset')
        for key in group:
            send('leave', key)
    print(edition, 'QR and game launches checked', len(party.minimum))

with tempfile.TemporaryDirectory() as work:
    stage = Path(work) / 'stage'
    _assemble(stage / title)
    target = root / 'delivery' / ('Shaloputy-' + edition)
    target.parent.mkdir(exist_ok=True)
    archive = shutil.make_archive(str(target), 'gztar' if system=='Linux' else 'zip', stage, title)
    unpack = Path(work) / 'Проверка релиза'
    if apple:
        subprocess.run(['ditto','-x','-k',archive,str(unpack)], check=True)
    else:
        shutil.unpack_archive(archive, unpack)
    entry = unpack / title / launch
    with subprocess.Popen([str(entry)], cwd=unpack, stdout=subprocess.PIPE,
                          start_new_session=not windows) as server:
        try:
            _exercise(server)
        finally:
            if server.poll() is None:
                if windows:
                    subprocess.run(['taskkill', '/T', '/F', '/PID', str(server.pid)], check=True)
                else:
                    os.killpg(server.pid, signal.SIGTERM)
                server.wait(timeout=15)
