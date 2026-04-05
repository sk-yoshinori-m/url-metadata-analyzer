"""
CSV → Excel 変換スクリプト
output/ フォルダ内の全 CSV を整形済み Excel (.xlsx) に変換する
"""
import sys
import glob
import os
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side, GradientFill
)
from openpyxl.utils import get_column_letter

# ── 色定数 ──────────────────────────────────────────
COLOR_HEADER_BG   = "1F4E79"   # ヘッダー背景（濃い青）
COLOR_HEADER_FG   = "FFFFFF"   # ヘッダー文字（白）
COLOR_ZEBRA       = "DDEEFF"   # ゼブラ（薄い青）
COLOR_ERROR       = "FFE0E0"   # エラー行（薄い赤）
COLOR_BORDER      = "CCCCCC"   # 罫線（薄いグレー）
COLOR_WHITE       = "FFFFFF"

FONT_NAME         = "Arial"
FONT_SIZE_DATA    = 10
FONT_SIZE_HEADER  = 11
MAX_COL_WIDTH     = 50
SHEET_NAME        = "メタデータ"

def thin_border(color: str = COLOR_BORDER) -> Border:
    side = Side(style="thin", color=color)
    return Border(left=side, right=side, top=side, bottom=side)

def process_csv(csv_path: str):
    """CSV を読み込み、整形した Excel を同じフォルダに出力する。"""
    # ── CSV 読み込み ──────────────────────────────────
    df = pd.read_csv(csv_path, encoding="utf-8-sig")
    row_count = len(df)

    # ── 出力パス ──────────────────────────────────────
    xlsx_path = os.path.splitext(csv_path)[0] + ".xlsx"

    # ── DataFrame → Excel (一時書き込み) ──────────────
    with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name=SHEET_NAME, index=False)

    # ── openpyxl で書式設定 ────────────────────────────
    wb = load_workbook(xlsx_path)
    ws = wb[SHEET_NAME]

    # status 列のインデックスを探す（大文字小文字不問）
    status_col_idx = None
    for col_idx, cell in enumerate(ws[1], start=1):
        if cell.value and str(cell.value).lower() == "status":
            status_col_idx = col_idx
            break

    # ── ヘッダー行の書式 ──────────────────────────────
    header_fill = PatternFill("solid", fgColor=COLOR_HEADER_BG)
    header_font = Font(name=FONT_NAME, size=FONT_SIZE_HEADER,
                       bold=True, color=COLOR_HEADER_FG)
    for cell in ws[1]:
        cell.fill   = header_fill
        cell.font   = header_font
        cell.border = thin_border()
        cell.alignment = Alignment(
            horizontal="center", vertical="center", wrap_text=False
        )

    # ── データ行の書式 ────────────────────────────────
    zebra_fill = PatternFill("solid", fgColor=COLOR_ZEBRA)
    error_fill = PatternFill("solid", fgColor=COLOR_ERROR)
    white_fill = PatternFill("solid", fgColor=COLOR_WHITE)
    data_font  = Font(name=FONT_NAME, size=FONT_SIZE_DATA)

    for row_idx, row in enumerate(ws.iter_rows(min_row=2), start=1):
        # エラー判定: status 列が "error"（大文字小文字不問）
        is_error = False
        if status_col_idx is not None:
            status_val = row[status_col_idx - 1].value
            if status_val and str(status_val).lower() == "error":
                is_error = True

        if is_error:
            row_fill = error_fill
        elif row_idx % 2 == 0:
            row_fill = zebra_fill
        else:
            row_fill = white_fill

        for cell in row:
            cell.fill      = row_fill
            cell.font      = data_font
            cell.border    = thin_border()
            cell.alignment = Alignment(
                vertical="center", wrap_text=False
            )

    # ── 列幅の自動調整（最大 50）─────────────────────
    for col_cells in ws.columns:
        max_len = 0
        col_letter = get_column_letter(col_cells[0].column)
        for cell in col_cells:
            if cell.value is not None:
                # 日本語は 2 バイト換算
                val_str = str(cell.value)
                width = sum(2 if ord(c) > 127 else 1 for c in val_str)
                max_len = max(max_len, width)
        adjusted = min(max_len + 2, MAX_COL_WIDTH)
        ws.column_dimensions[col_letter].width = adjusted

    # ── 1 行目を固定 ─────────────────────────────────
    ws.freeze_panes = "A2"

    wb.save(xlsx_path)
    return xlsx_path, row_count


def main():
    # プロジェクトルート（scripts/ の 3 階層上）の output/ を対象にする
    script_dir   = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(script_dir))))
    output_dir   = os.path.join(project_root, "output")
    csv_files    = glob.glob(os.path.join(output_dir, "*.csv"))

    if not csv_files:
        print("output/ フォルダに CSV ファイルが見つかりませんでした。")
        sys.exit(1)

    print(f"対象 CSV: {len(csv_files)} ファイル\n")
    for csv_path in sorted(csv_files):
        xlsx_path, row_count = process_csv(csv_path)
        print(f"  保存: {xlsx_path}")
        print(f"  処理行数: {row_count} 行\n")

    print("完了しました。")


if __name__ == "__main__":
    main()
