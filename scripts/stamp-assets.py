#!/usr/bin/env python3
"""index.html と manifest.webmanifest が読み込むファイルの URL に、中身から作った ?v= を付けなおす。

/assets は1日キャッシュされる（vercel.json）。同じ名前のまま CSS やアイコンの中身を変えると、
前に来た人のブラウザは新しい HTML と古い CSS を組み合わせて、ページが崩れて見える（2026-12-23）。
中身が変わると ?v= も変わるので、ブラウザは必ず新しいファイルを取りに行く。

    python3 scripts/stamp-assets.py          # 書きかえる
    python3 scripts/stamp-assets.py --check  # 古い ?v= が残っていたら 1 で終わる（書きかえない）
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ['index.html', 'manifest.webmanifest']
# サイトの中のファイルだけ。外のURL（github など）には触れない。
REF = re.compile(r'(?<![\w/.-])/?((?:assets/[\w./-]+|favicon\.png|apple-touch-icon\.png))(?:\?v=[0-9a-f]*)?')
REF_ABS = re.compile(r'(https://www\.atwig\.xyz/)(assets/[\w./-]+)(?:\?v=[0-9a-f]*)?')


def digest(rel: str) -> str:
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()[:10]


def stamp(text: str, missing: set) -> str:
    def local(m: re.Match) -> str:
        whole, rel = m.group(0), m.group(1)
        if not (ROOT / rel).is_file():
            missing.add(rel)
            return whole
        lead = '/' if whole.startswith('/') else ''
        return f'{lead}{rel}?v={digest(rel)}'

    def absolute(m: re.Match) -> str:
        base, rel = m.group(1), m.group(2)
        if not (ROOT / rel).is_file():
            missing.add(rel)
            return m.group(0)
        return f'{base}{rel}?v={digest(rel)}'

    text = REF_ABS.sub(absolute, text)
    # 絶対URLの中の assets/ は上で済ませたので、ドメインの直後は飛ばす。
    return REF.sub(lambda m: m.group(0) if text[max(0, m.start() - 20):m.start()].endswith('www.atwig.xyz/') else local(m), text)


def main() -> int:
    check = '--check' in sys.argv[1:]
    stale, missing = [], set()
    for name in PAGES:
        path = ROOT / name
        old = path.read_text(encoding='utf-8')
        new = stamp(old, missing)
        if new != old:
            stale.append(name)
            if not check:
                path.write_text(new, encoding='utf-8')
    for rel in sorted(missing):
        print(f'見つからないファイル: {rel}', file=sys.stderr)
    if check and stale:
        print('?v= が古い: ' + ', '.join(stale) + '（python3 scripts/stamp-assets.py を実行）', file=sys.stderr)
        return 1
    if not check:
        print('更新: ' + (', '.join(stale) if stale else 'なし'))
    return 1 if missing else 0


if __name__ == '__main__':
    sys.exit(main())
