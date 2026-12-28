#!/usr/bin/env python3
"""تنزيل تلاوات خمسة قراء من mp3quran.net.  مثال:
  python wirdi_download_audio.py minsh            (كل السور للمنشاوي)
  python wirdi_download_audio.py yasser 18 67     (الكهف والملك للدوسري)
  python wirdi_download_audio.py all              (الجميع، حجم كبير)
"""
import sys, pathlib, urllib.request
REC = {'minsh': (10, 'المنشاوي'), 'lhdan': (8, 'اللحيدان'), 'yasser': (11, 'الدوسري'),
       'qtm': (6, 'القطامي'), 'shur': (7, 'الشريم')}
args = sys.argv[1:]
if not args or args[0] not in [*REC, 'all']:
    sys.exit(__doc__ + '\nالقراء: ' + ' '.join(REC))
surahs = [int(x) for x in args[1:]] or range(1, 115)
failed = []
for key in (REC if args[0] == 'all' else [args[0]]):
    server, name = REC[key]
    folder = pathlib.Path('talawat') / name
    folder.mkdir(parents=True, exist_ok=True)
    for n in surahs:
        out = folder / f'{n:03}.mp3'
        if out.exists():
            continue
        url = f'https://server{server}.mp3quran.net/{key}/{n:03}.mp3'
        part = out.with_suffix('.part')
        try:
            urllib.request.urlretrieve(url, part)
            part.replace(out)
            print('OK', name, n)
        except Exception as e:
            failed.append(url)
            print('FAILED', name, n, e)
print('تعذر:', len(failed))
