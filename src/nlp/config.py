"""src/nlp/config.py - Module Configuration.

Author: Brandon Smith
Date: 2026-11

Stores configuration values for the web document EVTAL pipeline.
Source: arXiv research article on artificial intelligence in military operations.

Purpose

  Store configuration values for analyzing military AI research.

Analytical Questions

- What are the key themes in military AI research?
- What challenges are discussed in the research?
- Where should raw and processed data be stored?
"""

from pathlib import Path

# ============================================================
# API CONFIGURATION
# ============================================================

PAGE_URL: str = "https://arxiv.org/abs/2609.26507"

# Identify educational web mining requests.
HTTP_REQUEST_HEADERS: dict = {
    "User-Agent": "Mozilla/5.0 (educational-use; web-mining-course)"
}

# ============================================================
# PATH CONFIGURATION
# ============================================================

ROOT_PATH: Path = Path.cwd()
DATA_PATH: Path = ROOT_PATH / "data"
RAW_PATH: Path = DATA_PATH / "raw"
PROCESSED_PATH: Path = DATA_PATH / "processed"

RAW_HTML_PATH: Path = RAW_PATH / "military_ai_raw.html"
PROCESSED_CSV_PATH: Path = PROCESSED_PATH / "military_ai_processed.csv"
