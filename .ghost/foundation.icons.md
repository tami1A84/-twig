---
for: 8つのアプリのアイコンを置く、書き出す、並べるとき。サイト自身のアイコン（タブ、ホーム画面）、共有したときの画像。
materials:
  - .ghost/materials/icons/contact.jpg
  - .ghost/materials/icons/message.jpg
  - .ghost/materials/icons/post.jpg
  - .ghost/materials/icons/relay.jpg
  - .ghost/materials/icons/calendar.jpg
  - .ghost/materials/icons/photos.jpg
  - .ghost/materials/icons/invitation.jpg
  - .ghost/materials/icons/emoji.jpg
  - scripts/build-icons.py
---

## Usage

アイコンは、家族のいちばん強い共通点。どれも粘土で、柔らかい影を落とす。
元の絵は各アプリのリポジトリにあるものと同じ（カレンダー・写真・招待状・絵文字は、オーナーから受け取った絵。アプリのリポジトリができたら、そこへ同じ絵を置く）。サイトでは白い地だけを抜き、影は残して、紙の上に置いたように見せる。

## Rules

- 元の絵（1024×1024）は描き直さない、色を変えない。各アプリで元の絵が変わったら、`.ghost/materials/icons/` に入れ直して `scripts/build-icons.py` を実行する。
- サイトで使うのは書き出した `assets/icons/<app>-256.webp` と `-512.webp` だけ。`srcset` で両方を渡す。
- 角丸の枠、縁取り、背景の板を足さない。透明の地のまま置く（粘土の形がそのまま輪郭）。
- アイコンには `alt=""`。名前はすぐ横の文字で伝える。
- サイト自身のアイコン（`apple-touch-icon.png`、`favicon.png`、マニフェストのアイコン）は、はじめの4つを2×2に並べたもの（8つでは小さくなりすぎるため）。地は `--icon-ground`（白）、角丸は付けない（OSが付ける）。

## Never

- アイコンを傾ける、揺らす、浮かせるアニメーションをしない。代わりに、押したときだけ少し縮む。
- アイコンの代わりに絵文字やSF Symbolsを使わない。
