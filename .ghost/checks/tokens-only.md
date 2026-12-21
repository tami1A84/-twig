---
name: tokens-only
description: サイトのスタイルが tokens.css の役割名だけで書かれている。
severity: high
references:
  - foundation.color
  - foundation.type
---

`assets/site.css` と `index.html` の変更に、色の16進数・rgb()、`px` のフォントサイズ、
直接書いた時間（ms）や角丸が増えていないかを判定する。`assets/tokens.css` そのものの変更は対象外。
例外：線の太さ（0.5px、2px）、`outline-offset`、ブレークポイントの `min-width`。
