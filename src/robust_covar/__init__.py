# free signals: https://194-242-56-10.sslip.io/m/gh
from pathlib import Path
from .core import sample_cov, ledoit_wolf_cov, robust_covar

PROJECT_DIR = Path(__file__).resolve().parents[2]

MARKETS = ["euronext", "sp500"]
ESTIMATORS = {
    "sample": sample_cov,
    "ledoit_wolf": ledoit_wolf_cov,
    "robust": robust_covar,
}
