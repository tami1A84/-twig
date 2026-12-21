---
name: safari-viewport
description: Safariでの拡大、セーフエリア、ライト／ダーク、動きを減らす設定が守られている。
severity: medium
references:
  - platform.safari
  - foundation.motion
---

`viewport` に拡大の禁止がないこと、固定や端に触れる要素が `env(safe-area-inset-*)` を使っていること、
新しい色がライトとダークの両方で定義されていること、新しい動きが `prefers-reduced-motion: reduce` で止まることを判定する。
