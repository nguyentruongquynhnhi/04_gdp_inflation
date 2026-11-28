from __future__ import annotations

from pathlib import Path
import pandas as pd


def _resolve_csv_path(filename: str, custom_path: str | Path | None = None) -> Path:
    """Tìm đường dẫn tệp CSV dù chạy từ thư mục gốc, thư mục con hay notebooks."""
    if custom_path is not None:
        p = Path(custom_path)
        if p.exists():
            return p

    here = Path(__file__).resolve().parent
    candidates = [
        here.parent.parent / "data" / filename,
        here.parent / "data" / filename,
        Path("data") / filename,
        Path("..") / "data" / filename,
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate

    raise FileNotFoundError(
        f"Không tìm thấy tệp '{filename}'. Hãy đặt tệp vào thư mục data/ hoặc truyền tham số đường dẫn."
    )


def load_gdp_and_inflation_data(
    gdp_csv_path: str | Path | None = None,
    inflation_csv_path: str | Path | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Đọc dữ liệu tăng trưởng GDP (1985-2024) và lạm phát (1996-2024) của Việt Nam.

    Trả về:
        - df_gdp: toàn bộ chuỗi tăng trưởng GDP theo năm (cột Nam, Tang_truong_%)
        - df_inf: toàn bộ chuỗi lạm phát theo năm (cột Nam, Lam_phat_%)
        - df_merged: bảng gộp theo năm giai đoạn trùng khớp (1996-2024)
    """
    gdp_file = _resolve_csv_path("vietnam_gdp_growth_1985_2024.csv", gdp_csv_path)
    inf_file = _resolve_csv_path("vietnam_inflation_1996_2024.csv", inflation_csv_path)

    df_gdp = pd.read_csv(gdp_file)
    df_inf = pd.read_csv(inf_file)

    required_gdp = {"Nam", "Tang_truong_%"}
    required_inf = {"Nam", "Lam_phat_%"}
    if not required_gdp.issubset(df_gdp.columns):
        raise ValueError(f"Tệp {gdp_file} cần có các cột {required_gdp}, hiện có {list(df_gdp.columns)}.")
    if not required_inf.issubset(df_inf.columns):
        raise ValueError(f"Tệp {inf_file} cần có các cột {required_inf}, hiện có {list(df_inf.columns)}.")

    df_gdp = df_gdp[["Nam", "Tang_truong_%"]].copy()
    df_gdp["Nam"] = df_gdp["Nam"].astype(int)
    df_gdp["Tang_truong_%"] = df_gdp["Tang_truong_%"].astype(float)
    df_gdp = df_gdp.sort_values("Nam").reset_index(drop=True)

    df_inf = df_inf[["Nam", "Lam_phat_%"]].copy()
    df_inf["Nam"] = df_inf["Nam"].astype(int)
    df_inf["Lam_phat_%"] = df_inf["Lam_phat_%"].astype(float)
    df_inf = df_inf.sort_values("Nam").reset_index(drop=True)

    df_merged = pd.merge(df_gdp, df_inf, on="Nam", how="inner").sort_values("Nam").reset_index(drop=True)
    df_merged["Chenh_lech_GDP_tru_LP"] = df_merged["Tang_truong_%"] - df_merged["Lam_phat_%"]

    return df_gdp, df_inf, df_merged


def summarize_macro_relationship(df_merged: pd.DataFrame) -> dict[str, object]:
    """Tính toán các chỉ số thống kê và mối liên hệ giữa tăng trưởng GDP và lạm phát (1996-2024)."""
    pearson_corr = float(df_merged["Tang_truong_%"].corr(df_merged["Lam_phat_%"], method="pearson"))
    spearman_corr = float(df_merged["Tang_truong_%"].corr(df_merged["Lam_phat_%"], method="spearman"))

    stats_df = pd.DataFrame(
        {
            "Tang_truong_GDP_%": [
                round(float(df_merged["Tang_truong_%"].mean()), 2),
                round(float(df_merged["Tang_truong_%"].median()), 2),
                round(float(df_merged["Tang_truong_%"].std(ddof=1)), 2),
                round(float(df_merged["Tang_truong_%"].min()), 2),
                round(float(df_merged["Tang_truong_%"].max()), 2),
            ],
            "Lam_phat_%": [
                round(float(df_merged["Lam_phat_%"].mean()), 2),
                round(float(df_merged["Lam_phat_%"].median()), 2),
                round(float(df_merged["Lam_phat_%"].std(ddof=1)), 2),
                round(float(df_merged["Lam_phat_%"].min()), 2),
                round(float(df_merged["Lam_phat_%"].max()), 2),
            ],
        },
        index=["Trung bình", "Trung vị", "Độ lệch chuẩn", "Thấp nhất", "Cao nhất"],
    )

    max_inf_row = df_merged.loc[df_merged["Lam_phat_%"].idxmax()]
    min_inf_row = df_merged.loc[df_merged["Lam_phat_%"].idxmin()]
    max_gdp_row = df_merged.loc[df_merged["Tang_truong_%"].idxmax()]
    min_gdp_row = df_merged.loc[df_merged["Tang_truong_%"].idxmin()]

    highlights = {
        "period": f"{int(df_merged['Nam'].min())}–{int(df_merged['Nam'].max())}",
        "num_years": int(len(df_merged)),
        "pearson_r": round(pearson_corr, 4),
        "spearman_rho": round(spearman_corr, 4),
        "peak_inflation_year": int(max_inf_row["Nam"]),
        "peak_inflation_val": round(float(max_inf_row["Lam_phat_%"]), 2),
        "peak_inflation_gdp": round(float(max_inf_row["Tang_truong_%"]), 2),
        "lowest_inflation_year": int(min_inf_row["Nam"]),
        "lowest_inflation_val": round(float(min_inf_row["Lam_phat_%"]), 2),
        "highest_gdp_year": int(max_gdp_row["Nam"]),
        "highest_gdp_val": round(float(max_gdp_row["Tang_truong_%"]), 2),
        "lowest_gdp_year": int(min_gdp_row["Nam"]),
        "lowest_gdp_val": round(float(min_gdp_row["Tang_truong_%"]), 2),
    }

    return {
        "stats_table": stats_df,
        "highlights": highlights,
    }