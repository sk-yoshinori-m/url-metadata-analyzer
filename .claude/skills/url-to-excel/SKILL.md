---
name: url-to-excel
description: |
  output/ フォルダ内の CSV ファイルを読み込み、ヘッダー色付き・カラム幅調整済みの
  Excel (.xlsx) ファイルに整形して同じフォルダに出力する。
  「CSV を Excel にして」「メタデータをエクセルに変換して」
  「xlsx に出力して」「スプレッドシートに整形して」などのリクエストでトリガー。
version: 1.0.0
---

# url-to-excel Skill

output/ フォルダの CSV を読み込み、見やすく整形した Excel ファイルを出力する。

## 処理手順

### Step 1: 対象ファイルの確認
output/ フォルダ内の CSV ファイルを確認する。
複数ある場合は最新のファイル（ファイル名の日付が最新のもの）を使用する。

### Step 2: Excel への変換・整形
以下のコマンドでスクリプトを実行する。
```bash
python3 .claude/skills/url-to-excel/scripts/csv_to_excel.py
```

### Step 3: 完了報告
処理完了後、以下を報告する。
- 保存したファイルのパス
- 処理した行数
- 適用した書式の概要
