# AGENTS.md

@twig は、Nostrの8つのアプリ（連絡先・メッセージ・ポスト・リレー・カレンダー・写真・招待状・絵文字）をひとつの家族として見せるサイトと、そのブランドガイドです。
8つとも `<app>.atwig.xyz` で開けます（カレンダー・写真・招待状・絵文字は 2026-12-22 に加わった）。
8つを声で動かすゴースト（tami1A84/ghost、ghost.atwig.xyz）は、ギャラリーとは別の帯に置きます（2026-12-23）。
HTMLとCSSだけの静的なサイトで、ビルドの段階はありません。

## デザインとブランド

ページ、文言、画像を作る前に、必ず ghost のガイドを読んでください。

```sh
npx @design-intelligence/ghost gather "<これからやること>"
npx @design-intelligence/ghost pull <当てはまるID…>
```

- トークンの出どころは `assets/tokens.css` だけです。色・角丸・余白・時間を直接書かないでください。
- アプリのアイコンは `.ghost/materials/icons/` の元の絵から `python3 scripts/build-icons.py` で書き出します。描き直さないでください。
- CSS・アイコン・共有画像を変えたら、必ず `python3 scripts/stamp-assets.py` を実行して、`index.html` と `manifest.webmanifest` の `?v=` を付けなおしてください（`build-icons.py` は最後に自分で実行します）。`/assets` は1日キャッシュされるので、忘れると前に来た人には新しいHTMLと古いCSSが組み合わさって崩れて見えます（2026-12-23に起きた）。`python3 scripts/stamp-assets.py --check` で確かめられます。CIでも同じ確認をします。
- アプリの中の画面のことは、各アプリのリポジトリの `.ghost/` が決めます。このリポジトリのガイドで上書きしないでください。
- 変更したら `npx @design-intelligence/ghost validate` と
  `npx @design-intelligence/ghost review --base "$(git merge-base origin/main HEAD)"` を実行してください。
- 説明文は置きません。アプリごとに名前と一言だけです。
- アプリのリンク先、アプリについての約束、新しいアプリやページの追加は、実装する前に人間に確認してください。
- アプリで共通にする部品と決まり（鍵、サインイン、人の表し方、時刻、言葉、リレー）は、各アプリのリポジトリの `.ghost/foundation.family.md`（同じ文）にある。このリポジトリの `.ghost/foundation.family.md` は、家族として外に見せる場面だけを決める。
- 表示を速くする共通のコード（前回の内容の保存、写真の保存）のもとは `shared/cache/`。各アプリにはコピーを置き、直すときは一緒に直す。サイトには配信しない。
- ブロックの一覧（どのアプリでも同じ人を隠す）のコードのもとは `shared/blocks/`。扱いは `shared/cache/` と同じ。
- 8つのアプリの見た目は、それぞれ違ってよい（オーナーの決定、2026-12-22）。家族らしさは共通部品と共通の決まりで出す。新しい4つを家族に入れるときは `.ghost/foundation.newapps.md`。
- 新しいアプリのリポジトリを作る前は、人間に確認してください。
