---
for: 文字を含むものすべて。書体、大きさ、太さ、Dynamic Type、改行。
materials:
  - assets/tokens.css
---

## Usage

書体はシステムフォントだけ（日本語はヒラギノ）。Webフォントは読み込まない。
丸ゴシックはワードマークだけに使い、ほかの文字は角ゴシック。階層は大きさの前に、太さと余白で作る。

## Rules

- 文字のスタイルは `tokens.css` の `--text-*` だけ。
- ルートは `font: -apple-system-body`。大きさは `rem` か `clamp()`（`rem` を含む）で書き、`px` で書かない（線とアイコンは除く）。
- 見出しは `text-wrap: balance`、一言は `text-wrap: pretty`。日本語は `line-break: strict`。
- 帯の見出しは「〇〇。〇〇。」のように、短い句を句点で区切る。1行に収まらないときは句点のあとで折れるようにする。

## Never

- Webフォントや装飾的な書体を足さない。代わりに、`--font-ui` と `--font-rounded`。
- 数字を大きく主役にしない。
