# SSC CGL Knowledge Base — Lucent GK (visual modules)

A live, offline-capable reader for the Lucent GK knowledge base built for SSC CGL 2026 preparation. Each chapter of Lucent's General Knowledge is transformed into a 12-part visual learning module (comic story, background, timeline, flowchart, mind map, concept map, character cards, analogies, comparison tables, memory system, PYQs, one-page revision).

Live site: https://darkweb2024.github.io/ssc-cgl-knowledge/

## Status
1 of 48 chapters complete (Harappan Civilization — gold-standard template). The remaining chapters are built incrementally; this reader updates as each is added.

## How it works
- Content authored as markdown under the main SSC project (`05_Subjects/General_Awareness/Knowledge/`).
- `build_data.py` bundles the markdown into `data.js` (plain JS, no fetch — works from `file://` and GitHub Pages alike).
- `index.html` is a self-contained reader: sidebar navigation, light/dark theme, and a small markdown renderer that preserves the ASCII diagrams and tables.

## Rebuild after adding chapters
```
python build_data.py
```
Then commit and push. GitHub Pages serves the root of the `main` branch.
