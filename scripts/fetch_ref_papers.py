#!/usr/bin/env python3
"""
fetch_ref_papers.py — Download real published SIGMOD / VLDB / systems papers
into an isolated scratch directory and render architecture/layout figure pages
as 150-DPI PNGs for visual benchmarking before drawing Draw.io diagrams.

Example:
  python3 fetch_ref_papers.py --out /tmp/ref_papers --preset sigmod-vldb
  python3 fetch_ref_papers.py --out /tmp/ref_papers --url https://arxiv.org/pdf/2503.04422.pdf
"""

from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path
from typing import Dict, List, Tuple


PRESETS: Dict[str, List[Tuple[str, str]]] = {
    "sigmod-vldb": [
        ("polarkv_vldb26.pdf", "https://www.vldb.org/pvldb/vol18/p4491-li.pdf"),
        ("fastlanes_vldb25.pdf", "https://www.vldb.org/pvldb/vol18/p4629-afroozeh.pdf"),
        ("gaussdb_vector_vldb25.pdf", "https://www.vldb.org/pvldb/vol18/p4951-sun.pdf"),
        ("retroinfer_vldb26.pdf", "https://arxiv.org/pdf/2505.02922.pdf"),
        ("pdx_sigmod25.pdf", "https://arxiv.org/pdf/2503.04422.pdf"),
        ("starling_sigmod24.pdf", "https://arxiv.org/pdf/2401.02116.pdf"),
        ("rabitq_sigmod24.pdf", "https://arxiv.org/pdf/2405.12497.pdf"),
        ("leco_sigmod24.pdf", "https://arxiv.org/pdf/2306.15374.pdf"),
    ],
    "llm-systems": [
        ("polarkv_vldb26.pdf", "https://www.vldb.org/pvldb/vol18/p4491-li.pdf"),
        ("retroinfer_vldb26.pdf", "https://arxiv.org/pdf/2505.02922.pdf"),
    ],
    "formats-vectors": [
        ("fastlanes_vldb25.pdf", "https://www.vldb.org/pvldb/vol18/p4629-afroozeh.pdf"),
        ("pdx_sigmod25.pdf", "https://arxiv.org/pdf/2503.04422.pdf"),
        ("leco_sigmod24.pdf", "https://arxiv.org/pdf/2306.15374.pdf"),
        ("rabitq_sigmod24.pdf", "https://arxiv.org/pdf/2405.12497.pdf"),
        ("starling_sigmod24.pdf", "https://arxiv.org/pdf/2401.02116.pdf"),
    ],
}

FIG_CAPTION_RE = re.compile(r"(?:Figure|Fig\.)\s*[1-6]\s*[:.]\s*([^\n]{10,160})", re.IGNORECASE)
SYSTEM_KEYWORDS = (
    "architecture", "overview", "layout", "format", "framework", "pipeline",
    "design", "workflow", "bit", "index", "vector", "buffer", "storage", "prune",
    "quantization", "compression", "geometric", "comparison", "partition",
)


def download_pdf(url: str, dest: Path, timeout_s: int = 35) -> bool:
    if dest.exists() and dest.stat().st_size > 20_000 and dest.read_bytes()[:5] == b"%PDF-":
        return True
    res = subprocess.run(
        ["curl", "-sSL", "--max-time", str(timeout_s), "-o", str(dest), url],
        capture_output=True, text=True,
    )
    if res.returncode == 0 and dest.exists() and dest.stat().st_size > 20_000 and dest.read_bytes()[:5] == b"%PDF-":
        return True
    dest.unlink(missing_ok=True)
    return False


def extract_figure_pages(pdf_path: Path, out_dir: Path, max_pages: int = 8, dpi: int = 150) -> List[Tuple[Path, List[str]]]:
    import fitz  # PyMuPDF
    out_dir.mkdir(parents=True, exist_ok=True)
    rendered: List[Tuple[Path, List[str]]] = []
    doc = fitz.open(str(pdf_path))
    try:
        stem = pdf_path.stem
        for idx in range(min(max_pages, len(doc))):
            pg = doc[idx]
            txt = pg.get_text()
            caps = [m.group(0).strip() for m in FIG_CAPTION_RE.finditer(txt)]
            interesting = [c for c in caps if any(kw in c.lower() for kw in SYSTEM_KEYWORDS)]
            if not interesting and (len(pg.get_drawings()) > 45 and caps):
                interesting = caps
            if interesting:
                png = out_dir / f"{stem}_p{idx + 1}.png"
                pix = pg.get_pixmap(dpi=dpi)
                pix.save(str(png))
                rendered.append((png, interesting))
    finally:
        doc.close()
    return rendered


def main() -> int:
    ap = argparse.ArgumentParser(description="Download real SIGMOD/VLDB papers and render architecture figure PNGs.")
    ap.add_argument("--out", type=Path, required=True, help="Scratch directory for downloaded PDFs and rendered PNGs.")
    ap.add_argument("--preset", choices=sorted(PRESETS.keys()), default="sigmod-vldb")
    ap.add_argument("--url", action="append", default=[], help="Extra direct PDF URL(s) to fetch.")
    ap.add_argument("--max-pages", type=int, default=8, help="Scan first N pages per paper (default: 8).")
    ap.add_argument("--dpi", type=int, default=150, help="Render DPI (default: 150).")
    args = ap.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    render_dir = args.out / "rendered"

    targets: List[Tuple[str, str]] = list(PRESETS[args.preset])
    for i, u in enumerate(args.url, 1):
        fname = Path(u.split("?")[0]).name or f"custom_{i}.pdf"
        if not fname.endswith(".pdf"):
            fname += ".pdf"
        targets.append((fname, u))

    ok_pdfs = 0
    total_pngs = 0
    for fname, url in targets:
        dest = args.out / fname
        if download_pdf(url, dest):
            ok_pdfs += 1
            pages = extract_figure_pages(dest, render_dir, max_pages=args.max_pages, dpi=args.dpi)
            total_pngs += len(pages)
            print(f"[OK] {fname} ({dest.stat().st_size // 1024} KB) -> {len(pages)} figure page(s)")
            for png, caps in pages:
                print(f"     {png}: {' | '.join(caps[:2])}")
        else:
            print(f"[SKIP] {fname}: download failed ({url})")

    print(f"\nSummary: {ok_pdfs}/{len(targets)} PDFs downloaded, {total_pngs} figure pages rendered to {render_dir}")
    return 0 if ok_pdfs > 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
