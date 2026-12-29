"""Prepare a private configuration for one deployment."""
import argparse
import ipaddress
import os
from pathlib import Path
import secrets
import subprocess
from urllib.parse import urlsplit

parser = argparse.ArgumentParser(description='Настройка Шалопутов для Linux')
where = parser.add_mutually_exclusive_group(required=True)
where.add_argument('--url', help='Адрес сайта за вашим HTTPS-прокси')
where.add_argument('--ip', type=ipaddress.IPv4Address, help='Адрес для теста на порту 9443')
where.add_argument('--local', action='store_true', help='Только этот компьютер')
args = parser.parse_args()
os.chdir(Path(__file__).resolve().parents[1])
os.umask(0o077)
config=Path('.env')
if config.exists():
    parser.error('Файл .env уже существует. Для изменения настроек откройте его вручную.')
if args.ip:
    address=f'https://{args.ip}:9443'
    certs=Path('certs')
    certs.mkdir(exist_ok=True)
    if any(certs.iterdir()):
        parser.error('Папка certs уже содержит файлы. Существующий сертификат сохранён.')
    subprocess.run(['openssl','req','-x509','-newkey','rsa:2048','-nodes','-days','365',
        '-keyout','certs/server.key','-out','certs/server.crt','-subj',f'/CN={args.ip}',
        '-addext',f'subjectAltName=IP:{args.ip}'],check=True)
    subprocess.run(['openssl','x509','-in','certs/server.crt','-noout','-fingerprint','-sha256'],check=True)
elif args.local:
    address='http://127.0.0.1:8790'
else:
    address=args.url.rstrip('/')
    site=urlsplit(address)
    if site.scheme!='https' or not site.hostname or address!='https://'+site.netloc or not all(
        c.isascii() and (c.isalnum() or c in '.-:') for c in site.netloc
    ):
        parser.error('Нужен адрес вида https://play.example.org без пути.')
    if site.port==0:
        parser.error('Укажите корректный порт.')
with config.open('x') as out:
    print('PUBLIC_URL='+address,'ADMIN_PASSWORD='+secrets.token_urlsafe(27),
          'MAX_ROOMS=4','IDLE_HOURS=24','PUBLIC_ROOMS=0',sep='\n',file=out)
print('Настройки сохранены в .env. Админка после запуска',address+'/admin')
