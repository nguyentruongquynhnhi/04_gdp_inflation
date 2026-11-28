from __future__ import annotations

from pathlib import Path

from src.analysis import load_gdp_and_inflation_data, summarize_macro_relationship
from src.charts import plot_gdp_inflation_trends, plot_gdp_vs_inflation_relationship


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    img_dir = base_dir / "outputs" / "images"
    tbl_dir = base_dir / "outputs" / "tables"
    img_dir.mkdir(parents=True, exist_ok=True)
    tbl_dir.mkdir(parents=True, exist_ok=True)

    df_gdp, df_inf, df_merged = load_gdp_and_inflation_data()
    summary = summarize_macro_relationship(df_merged)
    highlights = summary["highlights"]
    stats_table = summary["stats_table"]

    df_merged.to_csv(tbl_dir / "gdp_inflation_1996_2024.csv", index=False)
    stats_table.to_csv(tbl_dir / "macro_summary_stats.csv")

    plot_gdp_inflation_trends(
        df_gdp=df_gdp,
        df_merged=df_merged,
        save_path=img_dir / "gdp_inflation_trends.png",
    )
    plot_gdp_vs_inflation_relationship(
        df_merged=df_merged,
        save_path=img_dir / "gdp_inflation_relationship.png",
    )

    print("=== TÓM TẮT PHÂN TÍCH GDP & LẠM PHÁT VIỆT NAM ===")
    for k, v in highlights.items():
        print(f"- {k}: {v}")
    print("\nBảng thống kê mô tả (1996–2024):")
    print(stats_table)
    print(f"\nĐã lưu bảng vào: {tbl_dir}")
    print(f"Đã lưu biểu đồ vào: {img_dir}")


if __name__ == "__main__":
    main()