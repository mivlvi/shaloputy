import hashlib, json, os, platform, re, secrets, shutil, subprocess, sys
import tarfile, tempfile, threading, time, urllib.request, zipfile
from pathlib import Path

VERSION='1.1.10'
PROJECT='mivlvi/shaloputy'
BASE='https://github.com/'+PROJECT+'/releases/download/'
WIN=sys.platform=='win32'
GAME='Шалопуты'+('.exe' if WIN else '')
PATCH='.Shaloputy-update'+('.exe' if WIN else '')
ROOT=Path(sys.executable).parent

def _asset():
    family={'darwin':'macOS','win32':'Windows','linux':'Linux'}[sys.platform]
    arch='arm64' if platform.machine().lower() in ('aarch64','arm64') and not WIN else 'x64'
    return 'Shaloputy-'+family+'-'+arch+('.tar.gz' if family=='Linux' else '.zip')

def _offer(metadata):
    tag=metadata['tag_name']
    if not re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+',tag) or metadata.get('prerelease') or metadata.get('draft'):return
    if tuple(map(int,tag[1:].split('.')))<=tuple(map(int,VERSION.split('.'))):return
    name=_asset()
    item=next(it for it in metadata['assets'] if it['name']==name)
    if item['browser_download_url']!=BASE+tag+'/'+name or not re.fullmatch('sha256:[a-f0-9]{64}',item['digest']):raise ValueError()
    return tag,item['browser_download_url'],item['digest'][7:]

def _unpack(archive,target):
    member='Шалопуты/'+GAME
    def write(source,size):
        if not 0<size<300_000_000:raise ValueError()
        with source,target.open('xb') as sink:
            shutil.copyfileobj(source,sink)
        if target.stat().st_size!=size:raise ValueError()
    if zipfile.is_zipfile(archive):
        with zipfile.ZipFile(archive) as bundle:
            write(bundle.open(member),bundle.getinfo(member).file_size)
    else:
        with tarfile.open(archive,'r:gz') as bundle:
            item=bundle.getmember(member)
            if not item.isfile():raise ValueError()
            write(bundle.extractfile(item),item.size)
    target.chmod(0o755)

def _fetch(offer,folder):
    _,url,digest=offer
    archive=folder/'release'
    checksum=hashlib.sha256()
    with urllib.request.urlopen(url,timeout=45) as response,archive.open('xb') as sink:
        if not response.url.startswith('https://'):raise ValueError()
        while chunk:=response.read(262144):
            checksum.update(chunk)
            sink.write(chunk)
            if sink.tell()>200_000_000:raise ValueError()
    if checksum.hexdigest()!=digest:raise ValueError()
    _unpack(archive,folder/GAME)
    return folder/GAME

def _launch(binary,*args,**flags):
    return subprocess.Popen([str(binary),*args],cwd=binary.parent,env=dict(os.environ,PYINSTALLER_RESET_ENVIRONMENT='1',**flags))

def _replace(source,destination):
    for attempt in range(80):
        try:return os.replace(source,destination)
        except PermissionError:
            if attempt==79:raise
            time.sleep(.25)

def switch():
    if not getattr(sys,'frozen',False) or Path(sys.executable).name!=PATCH:raise SystemExit(2)
    game=ROOT/GAME
    backup=ROOT/(GAME+'.previous')
    time.sleep(2)
    with tempfile.TemporaryDirectory(dir=ROOT) as folder:
        temp=Path(folder)
        shutil.copy2(ROOT/PATCH,temp/GAME)
        shutil.copy2(game,temp/'old')
        os.replace(temp/'old',backup)
        _replace(temp/GAME,game)
        marker=secrets.token_hex(16)
        ready=ROOT/('.ready-'+marker)
        try:
            child=_launch(game,SHALOPUTY_READY=marker)
            for _ in range(180):
                if ready.exists():
                    ready.unlink(missing_ok=True)
                    return
                if child.poll() is not None:break
                time.sleep(.5)
            if child.poll() is None:
                print('Проверьте запуск. Резервная копия:',backup)
                return
        except OSError:pass
        _replace(backup,game)
        _launch(game)

class ReleaseDesk:
    def __init__(self):
        self.offer=None
        self.busy=False
        self.checking=False
        self.server=None
        self.notice='Проверить обновления'
    def boot(self,server):
        self.server=server
        self.confirm()
        self.check()
    def confirm(self):
        ticket=os.environ.pop('SHALOPUTY_READY','')
        if re.fullmatch('[a-f0-9]{32}',ticket) and getattr(sys,'frozen',False):
            (ROOT/('.ready-'+ticket)).touch()
    def status(self):
        return dict(version=VERSION,message=self.notice,busy=self.busy or self.checking,
                    available=bool(self.offer),portable=bool(getattr(sys,'frozen',False) and Path(sys.executable).name==GAME))
    def check(self):
        if self.checking or self.busy or not self.server:return
        self.checking=True
        self.notice='Проверяем GitHub…'
        threading.Thread(target=self._lookup,daemon=True).start()
    def _lookup(self):
        try:
            with urllib.request.urlopen('https://api.github.com/repos/'+PROJECT+'/releases/latest',timeout=8) as reply:
                self.offer=_offer(json.loads(reply.read(1_000_000)))
            self.notice='Доступна '+self.offer[0] if self.offer else 'Установлена последняя версия'
        except Exception:
            self.notice='Проверка недоступна · можно играть офлайн'
        finally:self.checking=False
    def install(self):
        if not self.server or self.busy or self.checking or not self.offer or not self.status()['portable']:return
        self.busy=True
        self.notice='Скачиваем и проверяем архив…'
        threading.Thread(target=self._install,daemon=True).start()
    def _install(self):
        try:
            with tempfile.TemporaryDirectory(dir=ROOT) as folder:
                fresh=_fetch(self.offer,Path(folder))
                os.replace(fresh,ROOT/PATCH)
            self.notice='Перезапуск · откроется новая вкладка'
            _launch(ROOT/PATCH,'--apply-release')
            time.sleep(2)
            self.server.shutdown()
        except Exception:
            self.notice='Не удалось обновить. Проверьте сеть и доступ к папке.'
            self.busy=False

updates=ReleaseDesk()
