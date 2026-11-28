from pathlib import Path
import importlib
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
OUTPUTS_DIR = BASE_DIR / "outputs"
IMAGES_DIR = OUTPUTS_DIR / "images"
TABLES_DIR = OUTPUTS_DIR / "tables"

IMAGES_DIR.mkdir(parents=True, exist_ok=True)
TABLES_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="04 - GDP & Inflation Analysis")

if OUTPUTS_DIR.exists():
    app.mount("/outputs", StaticFiles(directory=str(OUTPUTS_DIR)), name="outputs")


def run_optional_pipeline() -> None:
    """Chạy bổ sung nếu src.analysis hoặc src.charts có hàm run_all() hoặc main()."""
    for mod_name in ("src.analysis", "src.charts"):
        try:
            mod = importlib.import_module(mod_name)
            for fn_name in ("run_all", "main"):
                fn = getattr(mod, fn_name, None)
                if callable(fn):
                    fn()
                    break
        except Exception:
            # Bỏ qua nếu module dùng tên hàm khác hoặc đã có sẵn file trong outputs/
            pass


@app.on_event("startup")
def on_startup() -> None:
    run_optional_pipeline()


def load_csv_safe(path: Path) -> dict:
    if not path.exists():
        return {"columns": [], "rows": []}
    df = pd.read_csv(path)
    return {
        "columns": list(df.columns),
        "rows": df.fillna("").to_dict(orient="records"),
    }


@app.get("/api/data")
def get_data():
    summary_stats = load_csv_safe(TABLES_DIR / "macro_summary_stats.csv")
    series_1996_2024 = load_csv_safe(TABLES_DIR / "gdp_inflation_1996_2024.csv")
    images = sorted([p.name for p in IMAGES_DIR.glob("*") if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}])
    return JSONResponse(
        {
            "summary_stats": summary_stats,
            "series_1996_2024": series_1996_2024,
            "images": images,
        }
    )


@app.get("/", response_class=HTMLResponse)
def index():
    html_path = BASE_DIR / "index.html"
    return HTMLResponse(content=html_path.read_text(encoding="utf-8"))