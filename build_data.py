"""Generate data.js for the SSC CGL Knowledge viewer from the Knowledge folder.

Reads the markdown knowledge base and emits a single data.js file holding the
navigation tree and every document's markdown text as plain JS (no fetch needed,
works from file:// and GitHub Pages alike).

Run: python build_data.py
"""
import json
from pathlib import Path

KB = Path(r"C:\PROJECTS\SSC_CGL\05_Subjects\General_Awareness\Knowledge")
OUT = Path(__file__).parent / "data.js"

# Curated reading order for a module's 12 files.
MODULE_ORDER = [
    ("README.md", "Overview & metadata"),
    ("story.md", "1. Comic story"),
    ("background.md", "2. Background"),
    ("timeline.md", "3. Timeline"),
    ("flowchart.md", "4. Flowchart"),
    ("mindmap.md", "5. Mind map"),
    ("conceptmap.md", "6. Concept map"),
    ("characters.md", "7. Character cards"),
    ("analogies.md", "8. Visual analogies"),
    ("comparison.md", "9. Comparison tables"),
    ("memory.md", "10. Memory system"),
    ("pyqs.md", "11. SSC PYQs"),
    ("revision.md", "12. One-page revision"),
]

docs = {}

def add(doc_id, path):
    docs[doc_id] = Path(path).read_text(encoding="utf-8")

# Top-level project docs
add("index", KB / "_INDEX.md")
add("log_processing", KB / "_processing_log.md")
add("log_error", KB / "_error_log.md")
add("log_skipped", KB / "_skipped_pages.md")
add("template", KB / "_TEMPLATE" / "MODULE_TEMPLATE.md")

# Harappan module
mod_dir = KB / "History" / "Ancient_India" / "01_Harappan_Civilization"
module_children = []
for fname, title in MODULE_ORDER:
    fpath = mod_dir / fname
    if fpath.exists():
        doc_id = f"harappan/{fname[:-3]}"
        add(doc_id, fpath)
        module_children.append({"type": "doc", "id": doc_id, "title": title})

tree = [
    {"type": "doc", "id": "index", "title": "Master Index (all 48 chapters)"},
    {"type": "group", "title": "History › Ancient India", "children": [
        {"type": "group", "title": "01 · Harappan Civilization  ✓", "children": module_children},
    ]},
    {"type": "group", "title": "Pipeline & logs", "children": [
        {"type": "doc", "id": "template", "title": "Module template (12-part)"},
        {"type": "doc", "id": "log_processing", "title": "Processing log"},
        {"type": "doc", "id": "log_error", "title": "Error / correction log"},
        {"type": "doc", "id": "log_skipped", "title": "Skipped-pages log"},
    ]},
]

data = {
    "generated": "2026-07-11",
    "chaptersDone": 1,
    "chaptersTotal": 48,
    "tree": tree,
    "docs": docs,
}

OUT.write_text("window.KB = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n",
               encoding="utf-8")
print(f"wrote {OUT} ({OUT.stat().st_size} bytes), {len(docs)} docs")
