---
name: icons-unaltered
description: アプリのアイコンを描き直さず、色を変えず、枠や板を足さずに使っている。
severity: high
references:
  - foundation.icons
---

アイコンの画像が `scripts/build-icons.py` で `.ghost/materials/icons/` から書き出したものか、
CSSで `filter`、`mix-blend-mode`、枠、角丸、背景の板、回転を足していないかを判定する。
