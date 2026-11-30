"""stage04_analyze.py.

Author: Brandon Smith
Date: 2026-11

Source: Analysis-ready Pandas DataFrame.
Sink: Military AI visualizations saved to data/processed/.

Purpose:
Analyze military AI research using token frequencies,
vocabulary statistics, and visualizations.

Analytical Questions:
- Which words appear most frequently?
- What themes are present in military AI research?
- What does the type-token ratio reveal about vocabulary diversity?
"""

# ============================================================
# Section 1. Setup and Imports
# ============================================================

from collections import Counter
import logging
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from wordcloud import WordCloud

# ============================================================
# Section 2. Define Helper Functions
# ============================================================


def _plot_top_tokens(
    tokens: list[str],
    top_n: int,
    output_path: Path,
    title: str,
    LOG: logging.Logger,
) -> None:
    """Plot a horizontal bar chart of the most frequent tokens."""
    counter = Counter(tokens)
    most_common = counter.most_common(top_n)

    if not most_common:
        LOG.warning("No tokens to plot.")
        return

    words, counts = zip(*most_common, strict=False)

    _, ax = plt.subplots(figsize=(10, 6))

    ax.barh(
        list(reversed(words)),
        list(reversed(counts)),
        color="steelblue",
    )

    ax.set_xlabel("Frequency")
    ax.set_title(title)

    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()

    LOG.info(f"  Saved bar chart to {output_path}")


def _plot_wordcloud(
    text: str,
    output_path: Path,
    title: str,
    LOG: logging.Logger,
) -> None:
    """Generate and save a word cloud from cleaned text."""
    if not text or text == "unknown":
        LOG.warning("No text available for word cloud.")
        return

    wc = WordCloud(
        width=800,
        height=400,
        background_color="white",
        max_words=80,
        colormap="viridis",
    ).generate(text)

    _, ax = plt.subplots(figsize=(12, 6))

    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    ax.set_title(title, fontsize=14)

    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()

    LOG.info(f"  Saved word cloud to {output_path}")


# ============================================================
# Section 3. Define Run Analyze Function
# ============================================================


def run_analyze(
    df: pd.DataFrame,
    LOG: logging.Logger,
    output_dir: Path = Path("data/processed"),
    top_n: int = 15,
) -> None:
    """Analyze military AI research and produce visualizations."""
    LOG.info("========================")
    LOG.info("STAGE 04: ANALYZE starting...")
    LOG.info("========================")

    output_dir.mkdir(parents=True, exist_ok=True)

    # Phase 4.1: Extract tokens and summary statistics.

    LOG.info("========================")
    LOG.info("PHASE 4.1: Extract tokens and summary statistics")
    LOG.info("========================")

    row = df.iloc[0]

    title: str = str(row.get("title", "unknown"))
    tokens_str: str = str(row.get("tokens", ""))
    token_count: int = int(row.get("token_count", 0))
    unique_token_count: int = int(row.get("unique_token_count", 0))
    type_token_ratio: float = float(row.get("type_token_ratio", 0.0))
    abstract_word_count: int = int(row.get("abstract_word_count", 0))
    author_count: int = int(row.get("author_count", 0))

    tokens: list[str] = tokens_str.split() if tokens_str else []

    LOG.info(f"  Paper: {title}")
    LOG.info(f"  Abstract word count (raw):    {abstract_word_count}")
    LOG.info(f"  Token count (clean):          {token_count}")
    LOG.info(f"  Unique token count:           {unique_token_count}")
    LOG.info(f"  Type-token ratio:             {type_token_ratio}")
    LOG.info(f"  Author count:                 {author_count}")

    # Phase 4.2: Generate token frequency bar chart.

    LOG.info("========================")
    LOG.info(f"PHASE 4.2: Top {top_n} token frequency - bar chart")
    LOG.info("========================")

    _plot_top_tokens(
        tokens=tokens,
        top_n=top_n,
        output_path=output_dir / "military_ai_top_tokens.png",
        title=f"Top {top_n} Tokens: {title}",
        LOG=LOG,
    )

    # Phase 4.3: Generate word cloud.

    LOG.info("========================")
    LOG.info("PHASE 4.3: Word cloud")
    LOG.info("========================")

    _plot_wordcloud(
        text=tokens_str,
        output_path=output_dir / "military_ai_wordcloud.png",
        title=f"Word Cloud: {title}",
        LOG=LOG,
    )

    # Phase 4.4: Display the most frequent tokens.

    LOG.info("========================")
    LOG.info("PHASE 4.4: Top token summary (inline)")
    LOG.info("========================")

    counter = Counter(tokens)
    top_tokens = counter.most_common(top_n)

    LOG.info(f"  Top {top_n} tokens by frequency:")

    for rank, (word, count) in enumerate(top_tokens, start=1):
        LOG.info(f"    {rank:>3}. {word:<30} {count}")

    LOG.info("Sink: visualizations saved to data/processed/")
    LOG.info("Analysis complete.")
