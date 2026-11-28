from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_gdp_inflation_trends(
    df_gdp: pd.DataFrame,
    df_merged: pd.DataFrame,
    save_path: str | Path | None = None,
) -> plt.Figure:
    """
    Vẽ biểu đồ diễn biến Tăng trưởng GDP và Lạm phát bằng seaborn:
    - Trái: Diễn biến song song Tăng trưởng GDP (%) và Lạm phát (%) giai đoạn 1996-2024.
    - Phải: Toàn bộ chuỗi Tăng trưởng GDP Việt Nam (1985-2024) để nhìn bối cảnh dài hạn.
    """
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 4.5))

    # 1. So sánh GDP & Lạm phát (1996-2024) ở dạng long-form cho seaborn.lineplot
    df_long = df_merged.melt(
        id_vars="Nam",
        value_vars=["Tang_truong_%", "Lam_phat_%"],
        var_name="Chi_tieu",
        value_name="Ty_le_pct",
    )
    label_map = {
        "Tang_truong_%": "Tăng trưởng GDP (%)",
        "Lam_phat_%": "Lạm phát (%)",
    }
    df_long["Chi_tieu"] = df_long["Chi_tieu"].map(label_map)

    sns.lineplot(
        data=df_long,
        x="Nam",
        y="Ty_le_pct",
        hue="Chi_tieu",
        marker="o",
        markersize=4.5,
        linewidth=1.8,
        palette=["#1f77b4", "#d62728"],
        ax=axes[0],
    )
    axes[0].axhline(0, color="#666666", linewidth=0.8, linestyle="--")
    axes[0].set_title("Tăng trưởng GDP & Lạm phát Việt Nam (1996–2024)")
    axes[0].set_xlabel("Năm")
    axes[0].set_ylabel("Tỷ lệ (%)")
    axes[0].legend(title="", loc="upper left", fontsize=8.5)

    # 2. Toàn bộ chuỗi Tăng trưởng GDP (1985-2024)
    sns.lineplot(
        data=df_gdp,
        x="Nam",
        y="Tang_truong_%",
        marker="s",
        markersize=4.0,
        linewidth=1.8,
        color="#2ca02c",
        ax=axes[1],
    )
    axes[1].axhline(0, color="#666666", linewidth=0.8, linestyle="--")
    axes[1].set_title("Tăng trưởng GDP Việt Nam giai đoạn 1985–2024")
    axes[1].set_xlabel("Năm")
    axes[1].set_ylabel("Tăng trưởng GDP (%)")

    plt.tight_layout()
    if save_path is not None:
        out_p = Path(save_path)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_p, dpi=150)

    return fig


def plot_gdp_vs_inflation_relationship(
    df_merged: pd.DataFrame,
    save_path: str | Path | None = None,
) -> plt.Figure:
    """
    Vẽ biểu đồ tương quan hồi quy (seaborn.regplot) giữa Tăng trưởng GDP và Lạm phát (1996-2024),
    kèm biểu đồ cột theo từng năm để quan sát các giai đoạn biến động mạnh.
    """
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 4.5))

    # 1. Biểu đồ scatter + đường xu hướng tuyến tính
    sns.regplot(
        data=df_merged,
        x="Tang_truong_%",
        y="Lam_phat_%",
        scatter_kws={"s": 42, "alpha": 0.8, "color": "#1f77b4"},
        line_kws={"color": "#d62728", "linewidth": 1.6},
        ax=axes[0],
    )
    for _, row in df_merged.iterrows():
        yr = int(row["Nam"])
        if yr in {2008, 2011, 2020, 2022}:
            axes[0].annotate(
                str(yr),
                (row["Tang_truong_%"], row["Lam_phat_%"]),
                textcoords="offset points",
                xytext=(5, 4),
                fontsize=8,
                fontweight="bold",
                color="#222222",
            )

    axes[0].set_title("Mối quan hệ giữa Tăng trưởng GDP & Lạm phát (1996–2024)")
    axes[0].set_xlabel("Tăng trưởng GDP (%)")
    axes[0].set_ylabel("Lạm phát (%)")

    # 2. Biểu đồ cột lạm phát theo năm (có tô nổi bật các năm lạm phát > 10%)
    df_bar = df_merged.copy()
    df_bar["Muc_lam_phat"] = df_bar["Lam_phat_%"].apply(
        lambda v: "Cao (> 10%)" if v > 10.0 else "Ổn định / Vừa phải (<= 10%)"
    )
    sns.barplot(
        data=df_bar,
        x="Nam",
        y="Lam_phat_%",
        hue="Muc_lam_phat",
        dodge=False,
        palette={"Cao (> 10%)": "#d62728", "Ổn định / Vừa phải (<= 10%)": "#4e79a7"},
        ax=axes[1],
    )
    axes[1].set_title("Lạm phát Việt Nam theo từng năm (1996–2024)")
    axes[1].set_xlabel("Năm")
    axes[1].set_ylabel("Lạm phát (%)")
    axes[1].tick_params(axis="x", rotation=75, labelsize=8)
    axes[1].legend(title="", loc="upper right", fontsize=8)

    plt.tight_layout()
    if save_path is not None:
        out_p = Path(save_path)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_p, dpi=150)

    return fig