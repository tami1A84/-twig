---
for: サイトのトップページ（index.html）を作る・直すとき。ヒーロー、ギャラリー、共通のこと、フッター。
materials:
  - index.html
  - assets/site.css
  - assets/tokens.css
---

## Usage

Appleの「アプリ」のページの流れを、4つのアプリに合わせて縮めたもの。
**決まっていること**：帯の順番、ヒーローの中身（ワードマーク、タグライン、4つのアイコンと名前）、タイルの中身と順番、主ボタンはタイルに1つ。
**選べること**：帯の見出しの言葉（`foundation.voice` の範囲で）、共通のことの項目（4つすべてに当てはまる事実だけ、最大3つ）。

## Rules

- 帯は上から：上部のバー、ヒーロー、ギャラリー「つながる。話す。受け取る。整える。」、共通のこと「どれも、同じしくみで。」、フッター。
- ヒーローのアイコンは、ページ内のそのアプリのタイル（`#contact` など）へのリンク。
- タイルの `id` は `contact`・`message`・`post`・`relay`。
- 共通のことの項目は、記号（線の絵、`--tint`）、名前、一言の3つだけ。
- フッターは、5つのリポジトリへのリンクと「The Unlicense」だけ。

## Never

- ヒーローに説明の段落やボタンを足さない。代わりに、4つのアイコンが入口になる。
- 帯を増やして、使い方や仕組みを説明しない。代わりに、各アプリへのリンク。

## Skeleton

```html
<header class="nav"><!-- ワードマーク（小）／4つの名前のリンク --></header>
<main id="top">
  <section class="hero"><!-- h1 ワードマーク／タグライン／4つのアイコンと名前 --></section>
  <section class="apps">
    <h2 class="section-title">つながる。話す。受け取る。整える。</h2>
    <ul class="gallery">
      <li class="tile tile--contact" id="contact"><!-- アイコン／h3 名前／一言／開く・ソース --></li>
      <!-- message, post, relay の順 -->
    </ul>
  </section>
  <section class="shared">
    <h2 class="section-title">どれも、同じしくみで。</h2>
    <ul class="features"><!-- 記号／h3 名前／一言 ×3まで --></ul>
  </section>
</main>
<footer class="footer"><!-- リポジトリへのリンク／The Unlicense --></footer>
```
