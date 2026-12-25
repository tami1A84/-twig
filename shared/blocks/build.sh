#!/bin/sh
# blocks.ts から、素の JavaScript のアプリ（連絡先・ポスト）用の blocks.js を書き出す。tsc と prettier が要る。
set -e
cd "$(dirname "$0")"
out=$(mktemp -d)
tsc blocks.ts --ignoreConfig --target es2022 --module esnext --strict --lib es2022,dom --outDir "$out"
prettier --no-config --single-quote --print-width 160 "$out/blocks.js" > blocks.js
