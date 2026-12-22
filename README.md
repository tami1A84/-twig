# @twig

ノスターは広大だわ。

| アプリ | リポジトリ |
| --- | --- |
| 連絡先 | [tami1A84/contact](https://github.com/tami1A84/contact) |
| メッセージ | [tami1A84/message](https://github.com/tami1A84/message) |
| ポスト | [tami1A84/post](https://github.com/tami1A84/post) |
| リレー | [tami1A84/relay](https://github.com/tami1A84/relay) |
| カレンダー | 準備中 |
| 写真 | 準備中 |
| 招待状 | 準備中 |
| 絵文字 | 準備中 |

## サイト

https://www.atwig.xyz/

`index.html` と `assets/` だけの静的なサイトです。置いたファイルがそのまま配信されます。

```sh
python3 -m http.server 8000   # http://localhost:8000
python3 scripts/build-icons.py  # アイコンを書き出し直す（Pillow と NumPy が必要）
```

## ブランドガイド

`.ghost/` にあります（[ghost](https://github.com/block/ghost)）。AGENTS.md を参照してください。
8つのアプリの中で同じにする見た目と操作感は `.ghost/foundation.system.md` と `.ghost/materials/system-tokens.css`、見本は `.ghost/materials/system.screens.html` です。

## ライセンス

[The Unlicense](LICENSE)（パブリックドメイン）
