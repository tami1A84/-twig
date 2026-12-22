---
for: 「@twig」のワードマークとタグライン「ノスターは広大だわ」を置く、書く、大きさを決めるとき。
materials:
  - assets/tokens.css
  - .ghost/materials/twig-banner.jpg
  - .ghost/materials/twig-banner-2.jpg
---

## Usage

ワードマークは、バナーの粘土の文字を、画面では文字として組む。画像にしないので、拡大しても、
文字サイズの設定を変えても崩れない。丸ゴシック（Safariの `ui-rounded`）が粘土の丸みに近い。

## Rules

- 表記は「@twig」。小文字、@を省かない、間にスペースを入れない。文中でも同じ。
- 書体は `--font-rounded`、太さ800。文字ごとの色は `--mark-at`・`--mark-t`・`--mark-w`・`--mark-i`・`--mark-g`。
- ヒーローのワードマークは `--text-mark`、上部のバーは `--text-mark-nav`。影や浮き彫りを付けない（粘土の質感はアイコンだけ）。
- 読み上げは「@twig」1語にする（`aria-label="@twig"`、色分けの `span` は `aria-hidden`）。
- タグライン「ノスターは広大だわ」は、ワードマークの下に `--text-tagline` と `--label-secondary` で1行。句点を付けない。
- バナーは2枚：はじめの4つ（`twig-banner.jpg`）と、これからの4つ（`twig-banner-2.jpg`）。どちらも、そのまま1枚の絵として使う。切り抜いたり、文字を足したりしない。
- 例外は、リンクを共有したときの画像（`assets/og.jpg`）だけ。1枚目のバナーの紙の地とワードマークに、8つのアイコンを4つずつ2段に並べて作る（`scripts/build-icons.py`）。

## Never

- ワードマークを1色や、グラデーションにしない。代わりに、文字ごとの粘土の色。
- タグラインを言い換えない、英訳しない。代わりに、そのままの7文字。
