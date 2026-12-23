# @twig

ノスターは広大だわ。

| アプリ | リポジトリ |
| --- | --- |
| 連絡先 | [tami1A84/contact](https://github.com/tami1A84/contact) |
| メッセージ | [tami1A84/message](https://github.com/tami1A84/message) |
| ポスト | [tami1A84/post](https://github.com/tami1A84/post) |
| リレー | [tami1A84/relay](https://github.com/tami1A84/relay) |
| カレンダー | [tami1A84/calendar](https://github.com/tami1A84/calendar) |
| 写真 | [tami1A84/photo](https://github.com/tami1A84/photo) |
| 招待状 | [tami1A84/invitation](https://github.com/tami1A84/invitation) |
| 絵文字 | [tami1A84/emoji](https://github.com/tami1A84/emoji) |
| ゴースト | [tami1A84/ghost](https://github.com/tami1A84/ghost) |

## サイト

https://www.atwig.xyz/

`index.html` と `assets/` だけの静的なサイトです。置いたファイルがそのまま配信されます。

```sh
python3 -m http.server 8000   # http://localhost:8000
python3 scripts/build-icons.py  # アイコンを書き出し直す（Pillow と NumPy が必要）
```

## ブランドガイド

`.ghost/` にあります（[ghost](https://github.com/block/ghost)）。AGENTS.md を参照してください。
新しい4つのアプリを家族に入れるときの決まりは `.ghost/foundation.newapps.md` です。

## ライセンス

[The Unlicense](LICENSE)（パブリックドメイン）
