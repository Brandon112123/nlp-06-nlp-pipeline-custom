
# Web Mining and Applied NLP Project Report

Web Mining and Applied NLP | Project 06 | Custom Report

Author: Brandon Smith

Date: November 2026

## Overview

This project applies natural language processing (NLP) to research on artificial intelligence in military operations.

The objective is to identify common themes and ethical challenges by extracting, cleaning, analyzing, and visualizing text from an academic research abstract.

The project follows the Extract, Validate, Transform, Analyze, Load (EVTAL) architecture.

## Research Question

What key themes and ethical challenges are discussed in research on artificial intelligence in military operations?

## Data Source

The custom project analyzes the following research article:

- [The Ethics of Artificial Intelligence in Military Operations](https://arxiv.org/abs/2609.26507)
- Source: arXiv
- Submitted: September 22, 2026
- Authors: Nicolas Drapier, Florian Mauberger, Aladine Chetouani, and Aurelien Chateigner

The pipeline extracts the abstract and associated metadata directly from the HTML page.

## Tools and Methods

The project uses:

- Python for pipeline orchestration and processing.
- Requests for retrieving HTML documents.
- BeautifulSoup for parsing HTML content.
- spaCy for tokenization and text processing.
- Pandas for structured data transformation.
- Matplotlib for token frequency visualizations.
- WordCloud for visual exploration of vocabulary.
- CSV for persistent output.
- Logging for execution records.
- Ruff, ty, and pytest for code verification.
- Zensical and GitHub Pages for published documentation.

The pipeline implements five stages:

- **Extract** - retrieve HTML and preserve the raw document.
- **Validate** - verify the expected HTML structure.
- **Transform** - extract metadata, clean text, and engineer NLP features.
- **Analyze** - calculate token frequencies and create visualizations.
- **Load** - save the processed dataset to a CSV file.

The Transform stage uses spaCy with the `en_core_web_sm` English language model.

## Small Technical Modification

I changed the token frequency chart from displaying 20 tokens to 15 tokens.

I predicted that displaying fewer tokens would improve readability without changing the underlying data.

The chart successfully displayed 15 tokens, while the token count, unique token count, and type-token ratio remained unchanged.

This experiment demonstrated that visualization settings can improve readability without affecting the underlying analysis.

## Custom Application

I modified the original pipeline to analyze military AI research instead of the original Agents of Chaos article.

I updated the configuration, visualization filenames, and automated smoke test to support the custom application while preserving the original project outputs.

## Results

The following table compares the original and custom project results.

| Metric | Original | Custom |
| --- | ---: | ---: |
| Abstract word count | 177 | 171 |
| Cleaned tokens | 130 | 111 |
| Unique tokens | 118 | 93 |
| Type-token ratio | 0.9077 | 0.8378 |
| Author count | 38 | 4 |

The custom article had a lower type-token ratio, indicating more repetition in its cleaned vocabulary compared with the original article.

### Token Frequency Chart

![Military AI Token Frequency](images/military_ai_top_tokens.png)

The most frequent tokens were systems, accountability, judgment, and governance. Each appeared three times.

### Word Cloud

![Military AI Word Cloud](images/military_ai_wordcloud.png)

The word cloud provides a visual representation of recurring vocabulary and highlights important themes within the research abstract.

## Verification

To run the custom pipeline:

    uv sync
    uv run python -m nlp.pipeline_web_html

A successful execution displays:

    Pipeline executed successfully!

The following custom artifacts are created:

- `data/raw/military_ai_raw.html`
- `data/processed/military_ai_processed.csv`
- `data/processed/military_ai_top_tokens.png`
- `data/processed/military_ai_wordcloud.png`

The automated smoke test passed with 82.46% code coverage, exceeding the required 20%.

To run the automated test:

    uv run python -m pytest

## Interpretation

The results suggest that accountability, governance, and human judgment are important themes in the selected military AI research article.

The frequency of these terms suggests that the article focuses not only on AI technology but also on responsible implementation and human oversight.

This project demonstrates how NLP can help identify recurring themes in academic research and provide a starting point for further investigation.

## Limitations

The analysis is limited to one research abstract rather than the full article or multiple research papers.

Word frequency also does not fully capture context or meaning. Frequently occurring words may not necessarily represent the most important ideas.

## Next Steps

Future research could expand the pipeline to analyze multiple military AI research articles and compare recurring themes across different publications.

Additional NLP techniques, such as topic modeling, could help identify broader patterns and relationships.

## Documentation Index

- **Home** - this landing page
- [**Project Instructions**](project-instructions.md)
- [**Glossary**](glossary.md)
- [**NLP Evolution**](nlp-evolution.md)

## Project Links

- [GitHub Repository](https://github.com/Brandon112123/nlp-06-nlp-pipeline-custom)
- [Custom Pipeline](https://github.com/Brandon112123/nlp-06-nlp-pipeline-custom/blob/main/src/nlp/pipeline_web_html.py)
- [Custom Configuration](https://github.com/Brandon112123/nlp-06-nlp-pipeline-custom/blob/main/src/nlp/config.py)
- [Transform Stage](https://github.com/Brandon112123/nlp-06-nlp-pipeline-custom/blob/main/src/nlp/stage03_transform.py)
- [Analyze Stage](https://github.com/Brandon112123/nlp-06-nlp-pipeline-custom/blob/main/src/nlp/stage04_analyze.py)

## Project Resources

- [Project Instructions](project-instructions.md)
- [NLP Evolution](nlp-evolution.md)
- [Professional Python Guide](https://denisecase.github.io/pro-analytics-02/)
- [Professional Python Project Explainer](https://pup-pack.github.io/professional-python-project-explainer/)

## Acknowledgments

This project is adapted from the original NLP pipeline developed by Denise Case for Web Mining and Applied NLP.
