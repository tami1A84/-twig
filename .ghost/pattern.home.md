---
for: サイトのトップページ（index.html）を作る・直すとき。ヒーロー、ギャラリー、共通のこと、これから、フッター。
materials:
  - index.html
  - assets/site.css
  - assets/tokens.css
---

## Usage

Appleの「アプリ」のページの流れを、8つのアプリに合わせて縮めたもの。
**決まっていること**：帯の順番、ヒーローの中身（ワードマーク、タグライン、8つのアイコンと名前を4つずつ2段）、タイルの中身と順番、主ボタンはタイルに1つ。
**選べること**：帯の見出しの言葉（`foundation.voice` の範囲で）、共通のことの項目（開けるアプリすべてに当てはまる事実だけ、最大3つ）。

## Rules

- 帯は上から：上部のバー、ヒーロー、ギャラリー「友だち。おしゃべり。便り。通り道。」（はじめの4つ）、そのすぐ下にギャラリー「約束。思い出。集まり。気持ち。」（あとの4つ）、ゴーストの帯「ひと声。」、共通のこと「どれも、同じしくみで。」、フッター。まだ開けないアプリがあるときだけ、共通のことの下に「これから。」の帯を置く。
- 「これから」の帯は、ギャラリーと同じタイル。主ボタンの代わりに「準備中」（`--label-secondary`）。共通のことの帯より下に置き、「どれも」が開けるアプリだけを指すようにする。
- ヒーローのアイコンは、ページ内のそのアプリのタイル（`#contact` など）へのリンク。
- ギャラリーは2つ：はじめの4つ（連絡先・メッセージ・ポスト・リレー）と、その下にあとの4つ（カレンダー・写真・招待状・絵文字）。見出しもそれぞれに付ける。1つのギャラリーや1つの見出しに8つをまとめない（オーナーの指示、2026-12-22）。
- ゴーストの帯：黒い地にゴーストの舞台の深い青緑、見出し「ひと声。」、1本の白い縦の線、アイコン、名前、一言、「開く」と「ソース」。中央にそろえる。ページで黒い帯はここだけ。ヒーローのアイコンには足さない（ヒーローは8つの場所の入口）。`id="ghost"`。
- タイルの `id` は `contact`・`message`・`post`・`relay`・`calendar`・`photos`・`invitation`・`emoji`。「これから」の帯は `id="next"`。
- 上部のバーのリンクは、開けるアプリの名前（あれば「これから」も）。
- 共通のことの項目は、記号（線の絵、`--tint`）、名前、一言の3つだけ。
- フッターは、あるリポジトリへのリンクと「The Unlicense」だけ。

## Never

- ヒーローに説明の段落やボタンを足さない。代わりに、8つのアイコンが入口になる。
- 帯を増やして、使い方や仕組みを説明しない。代わりに、各アプリへのリンク。

## Skeleton

```html
<header class="nav"><!-- ワードマーク（小）／8つとゴーストの名前のリンク --></header>
<main id="top">
  <section class="hero"><!-- h1 ワードマーク／タグライン／8つのアイコンと名前 --></section>
  <section class="apps">
    <h2 class="section-title">友だち。おしゃべり。便り。通り道。</h2>
    <ul class="gallery">
      <li class="tile tile--contact" id="contact"><!-- アイコン／h3 名前／一言／開く・ソース --></li>
      <!-- message, post, relay の順 -->
    </ul>
  </section>
  <section class="apps">
    <h2 class="section-title">約束。思い出。集まり。気持ち。</h2>
    <ul class="gallery"><!-- calendar, photos, invitation, emoji の順 --></ul>
  </section>
  <section class="voice" id="ghost"><!-- h2 ひと声。／縦の線／アイコン／h3 ゴースト／一言／開く・ソース --></section>
  <section class="shared">
    <h2 class="section-title">どれも、同じしくみで。</h2>
    <ul class="features"><!-- 記号／h3 名前／一言 ×3まで --></ul>
  </section>
</main>
<footer class="footer"><!-- リポジトリへのリンク／The Unlicense --></footer>
```
