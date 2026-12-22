---
for: HTMLのhead、メタ情報、アイコン、画像、CSSの新しい機能、ギャラリーのスクロール、配信の設定。
materials:
  - index.html
  - manifest.webmanifest
  - vercel.json
  - assets/og.jpg
---

## Usage

前提は **iOS 18以降・macOS 15以降のSafari**。JavaScriptを使わず、HTMLとCSSだけでSafariの持ち味を引き出す：
Dynamic Type、`ui-rounded`、`light-dark()`、すりガラス、慣性スクロールとスナップ、スクロール連動アニメーション（Safari 26）。
新しい機能は `@supports` で囲み、使えないSafariでもページの中身は同じに見えるようにする。

## Rules

### head

- ビューポートは `width=device-width, initial-scale=1, viewport-fit=cover`。拡大を禁止しない（Obligation）。
- `theme-color` はライトとダークで2つ（`--bg` の値）。`color-scheme` は `light dark`。
- `format-detection` で電話番号の自動リンクを止める。`apple-mobile-web-app-title` は「@twig」。
- `apple-touch-icon.png`（180px）と `favicon.png`（32px）は `scripts/build-icons.py` で作る。

### 画像

- アイコンは WebP（透明の地）。`width`・`height` を書いて、読み込み中にずれないようにする。
- ヒーローの上の段の4つは `fetchpriority="high"`、下の段の4つは優先なし、それより下は `loading="lazy"`。どれも `decoding="async"`。

### CSS

- 浮かぶのは上部のバーだけ。すりガラスは `-webkit-backdrop-filter` と `backdrop-filter` の両方を書き、使えないときは `--glass-fallback` の不透明な面。
- ギャラリーは `overscroll-behavior-x: contain` で、横に払ったときにページが戻らないようにする。スクロールバーは隠す。
- 画面の外の帯は `content-visibility: auto`。
- 押せるものは `-webkit-tap-highlight-color: transparent` と `touch-action: manipulation`。
- `prefers-reduced-motion` と `prefers-contrast: more` に応える。

### 配信

- サイトのドメインは `www.atwig.xyz`（オーナーの決定、2026-12-21）。`atwig.xyz` は `www` へ恒久的に転送する。
- `canonical`、`og:url`、`og:image`、`sitemap.xml`、`robots.txt` の URL は、このドメインの絶対 URL で書く。
- 共有したときの画像は `assets/og.jpg`（1200×630、バナーから `scripts/build-icons.py` で作る）。
- JavaScriptを置かない。`vercel.json` のCSPは `script-src 'none'`。スクリプトを足すときは、CSPを先に人間に確認する。
- `.ghost/`、`scripts/` は配信しない（`.vercelignore`）。

## Never

- `user-scalable=no` や `maximum-scale` を使わない。
- フレームワークやビルドの段階を足さない。代わりに、置いたファイルがそのまま配信される形を保つ。
- 他のサイトの画像、フォント、計測のスクリプトを読み込まない。代わりに、すべて同じドメインから。
