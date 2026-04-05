# URL Metadata Analyzer

Astro 5 (SSR) + Tailwind CSS + TypeScript + Cheerio で構築した URL メタデータ抽出ツール。

## 技術スタック

- **Astro 5** — SSR モード (`output: 'server'`)、Node アダプター (`standalone`)
- **Tailwind CSS 4** — `@tailwindcss/vite` プラグイン経由
- **TypeScript** — `strict` モード
- **Cheerio** — HTML パース・メタデータ抽出

## ディレクトリ構成

```
src/
  lib/
    metadata.ts       # Cheerio による HTML パースと CSV ユーティリティ
  pages/
    index.astro       # メイン UI（フォーム・テーブル・クライアント JS）
    api/
      analyze.ts      # POST /api/analyze — URL からメタデータ抽出
      export-csv.ts   # POST /api/export-csv — output/ に CSV 保存
output/               # 生成された CSV（.gitignore 済み）
```

## 抽出するメタデータ

| フィールド | 取得元 |
|---|---|
| title | `<title>` |
| metaDescription | `<meta name="description">` |
| ogTitle | `<meta property="og:title">` |
| ogDescription | `<meta property="og:description">` |
| ogImage | `<meta property="og:image">` |
| canonical | `<link rel="canonical">` |
| charset | `<meta charset>` |
| robots | `<meta name="robots">` |
| h1 | 最初の `<h1>` |

## 開発

```bash
npm run dev       # 開発サーバー起動 (http://localhost:4321)
npm run build     # プロダクションビルド
npm run preview   # ビルド結果のプレビュー
```

## CSV 出力

- 保存先: `output/metadata_<timestamp>.csv`
- エンコーディング: UTF-8 BOM 付き（Excel 対応）
