"""Turn both PDF editions into vector pages, a text layer and a share image for the site."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json
import re
import shutil
import pymupdf as pdf

SITE = Path(__file__).resolve().parent.parent
PDFS = SITE.parent / "output" / "pdf"
PUBLIC, DATA = SITE / "public", SITE / "src" / "data"


def shrink(svg):
    """Drop editor metadata and round coordinates to a thousandth."""
    svg = re.sub(r' (?:data-text|xmlns:inkscape|inkscape:\w+)="[^"]*"', "", svg)
    svg = re.sub(r"-?\d*\.\d{4,}", lambda m: f"{float(m[0]):.3f}".rstrip("0").rstrip("."), svg)
    return re.sub(r">\s+<", "><", svg)


def spans(page):
    """Return x, baseline, width, size and text for every run of text."""
    out = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            for s in line["spans"]:
                if s["text"].strip():
                    x, y = s["origin"]
                    out.append([round(x, 1), round(y, 1), round(s["bbox"][2]-x, 1), round(s["size"], 2),
                                s["text"].rstrip()])
    return out


def links(page):
    out = []
    for link in page.get_links():
        target = link["page"]+1 if link["kind"] == pdf.LINK_GOTO else link["uri"]
        out.append([*(round(v, 1) for v in link["from"]), target])
    return out


def edition(lang):
    source = PDFS / f"Agentic-Software-Engineering-{lang}.pdf"
    code = lang.lower()
    doc = pdf.open(source)
    folder = PUBLIC / "pages" / code
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    pages = []
    for page in doc:
        n = page.number+1
        (folder / f"{n}.svg").write_text(shrink(page.get_svg_image(text_as_path=True)), encoding="utf-8")
        entry = {"s": spans(page), "a": links(page)}
        boxes = [[*(round(v, 1) for v in w.rect), w.field_name, w.field_label] for w in page.widgets()]
        if boxes:
            entry["c"] = boxes
        pages.append(entry)
    (PUBLIC / "text").mkdir(exist_ok=True)
    (PUBLIC / "text" / f"{code}.json").write_text(
        json.dumps(pages, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    shutil.copy(source, PUBLIC / source.name)
    DATA.mkdir(exist_ok=True)
    toc = [{"level": level, "title": title, "page": page} for level, title, page in doc.get_toc()]
    (DATA / f"{code}.json").write_text(json.dumps(
        {"pages": len(doc), "edition": doc.metadata["subject"].split()[-1], "toc": toc}, ensure_ascii=False),
        encoding="utf-8")
    # The top of the cover holds the title at the 1.91:1 ratio used by link previews.
    w = doc[0].rect.width
    clip = pdf.Rect(0, 100, w, 100 + w*630/1200)
    doc[0].get_pixmap(matrix=pdf.Matrix(1200/w, 1200/w), clip=clip).save(PUBLIC / f"share-{code}.png")
    return lang, len(doc)


if __name__ == "__main__":
    PUBLIC.mkdir(exist_ok=True)
    with ProcessPoolExecutor(2) as pool:
        for lang, count in pool.map(edition, ("CS", "EN")):
            print(lang, count, "pages")
