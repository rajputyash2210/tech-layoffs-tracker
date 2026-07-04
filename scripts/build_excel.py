import pandas as pd
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path

OUTPUT_DIR = Path("output")
CHARTS_DIR = OUTPUT_DIR / "charts"
EXCEL_PATH = OUTPUT_DIR / "layoffs_summary.xlsx"

HEADER_FILL = PatternFill(start_color="1F2937", end_color="1F2937", fill_type="solid")
HEADER_FONT = Font(color="FFFFFF", bold=True)

def write_df_sheet(wb, sheet_name, csv_path, title):
    df = pd.read_csv(csv_path)
    ws = wb.create_sheet(sheet_name)

    ws["A1"] = title
    ws["A1"].font = Font(size=14, bold=True)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(df.columns))

    start_row = 3
    for col_idx, col_name in enumerate(df.columns, start=1):
        cell = ws.cell(row=start_row, column=col_idx, value=col_name)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center")

    for row_idx, row in enumerate(df.itertuples(index=False), start=start_row + 1):
        for col_idx, value in enumerate(row, start=1):
            ws.cell(row=row_idx, column=col_idx, value=value)

    for col_idx, col_name in enumerate(df.columns, start=1):
        max_len = max(df[col_name].astype(str).map(len).max(), len(col_name))
        ws.column_dimensions[chr(64 + col_idx)].width = min(max_len + 3, 40)

    return ws

def add_chart_sheet(wb, sheet_name, image_path, title):
    ws = wb.create_sheet(sheet_name)
    ws["A1"] = title
    ws["A1"].font = Font(size=14, bold=True)
    img = XLImage(str(image_path))
    img.width = img.width * 0.75
    img.height = img.height * 0.75
    ws.add_image(img, "A3")
    return ws

def main():
    wb = Workbook()
    wb.remove(wb.active)  # remove default empty sheet

    write_df_sheet(wb, "Quarterly Trend", OUTPUT_DIR / "layoffs_by_quarter.csv",
                    "Tech Layoffs by Quarter (2020-2024)")
    write_df_sheet(wb, "Top Companies", OUTPUT_DIR / "top_companies_by_headcount.csv",
                    "Top 15 Companies by Employees Laid Off")
    write_df_sheet(wb, "Industry Breakdown", OUTPUT_DIR / "industry_breakdown.csv",
                    "Top 15 Industries by Total Layoffs")
    write_df_sheet(wb, "Country Breakdown", OUTPUT_DIR / "country_breakdown.csv",
                    "Top 15 Countries by Total Layoffs")

    add_chart_sheet(wb, "Chart - Quarterly", CHARTS_DIR / "quarterly_trend.png",
                     "Quarterly Trend Chart")
    add_chart_sheet(wb, "Chart - Companies", CHARTS_DIR / "top_companies.png",
                     "Top Companies Chart")
    add_chart_sheet(wb, "Chart - Industry", CHARTS_DIR / "industry_breakdown.png",
                     "Industry Breakdown Chart")

    wb.save(EXCEL_PATH)
    print(f"Saved Excel summary to {EXCEL_PATH}")

if __name__ == "__main__":
    main()