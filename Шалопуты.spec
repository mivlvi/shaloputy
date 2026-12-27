# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['party.py'],
    pathex=[],
    binaries=[],
    datas=[(f"dreams{sheet}.webp",".") for sheet in range(4)]+[('index.html', '.'),('evening.js','.'),('howto.js','.'), ('more.js','.'), ('pairs.js','.'), ('arcade.js','.'),('midnight.js','.'),('masks.js','.'),('spotlight.js','.'),('songbook.gz','.'),('booth.js','.'),('studio.js','.'),('studio.zip','.'),('menagerie.webp','.'), ('avatars.js','.'), ('badge.png','.'), ('stickers.webp','.'), ('party.ico','.'), ('brain.npz', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['matplotlib', 'pandas', 'scipy', 'tkinter'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Шалопуты',
    icon='party.ico',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
