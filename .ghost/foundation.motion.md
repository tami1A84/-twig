---
for: 押したときの反応、スクロール、アンカーへの移動、動きを減らす設定。
materials:
  - assets/tokens.css
---

## Usage

動きは状態が変わった証拠としてだけ使う。ページは静かな紙。ギャラリーはSafariの慣性スクロールとスナップに任せる。

## Rules

- 押したら `:active` で `--press-scale` に縮む（アイコン、主ボタン）か、不透明度（テキストのリンク）。時間は `--dur-fast`。
- 上部のバーの下の線は、スクロールし始めたときに出る（`animation-timeline: scroll()`、対応していないSafariでは常に出す）。
- アンカーへの移動は `scroll-behavior: smooth`。ただし `prefers-reduced-motion: reduce` では即座に移動し、縮む動きも止める。

## Never

- スクロールのたびに要素をフェードイン・スライドインさせない。
- 浮かぶ・揺れる・光が流れる飾り、自動で動くカルーセルを入れない。
