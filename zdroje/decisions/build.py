"""Extend the 125-page guide. Run with the previous PDF, EN.md or CS.md, and a new PDF path."""
import re
import sys
from pathlib import Path

import pymupdf as pdf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "field-notes"))
from append import BLUE, H, INK, MUTED, PALE, RULE, W, Layout, Type, append_bookmarks, draw, rgb

INDEX = 126
SECTIONS = (
    (127, "Choose the work", "Výběr práce"),
    (133, "Rules that catch mistakes", "Pravidla, která zachytí chybu"),
    (139, "Inside T3 Code", "Jak pracuje T3 Code"),
    (145, "From a branch to a release", "Od větve k vydání"),
    (151, "Handoffs and recovery", "Předání a obnova"),
    (157, "Tools and delivery", "Nástroje a vydání"),
)
TOTAL = 162


def jump(layout, rect, target, label, x, y):
    width = layout.line(label, x, y, "SegoeUI-Semibold", 12, BLUE)
    if x + width > rect.x1:
        raise ValueError(f"Navigation label too long: {label}")
    layout.page.insert_link({"kind": pdf.LINK_GOTO, "page": target-1, "from": rect})


def navigation(doc, fonts, en, sections):
    old = [(n, title) for level, title, n in doc.get_toc() if level == 1 and 82 <= n < INDEX]
    if [n for n, _ in old] != [82, 88, 96, 104, 112, 118, 122]:
        raise ValueError("Unexpected chapter order in the base PDF")
    a = Layout(doc[1], fonts)
    label = "More chapters   82–162" if en else "Další kapitoly   82–162"
    jump(a, pdf.Rect(240, 654, 477, 685), INDEX, label, 261, 677)
    a.finish()
    # Earlier editions end at these pages. Reuse the free space after each original footer.
    for n, _ in old + [(INDEX, "")]:
        page = doc[n-2]
        a = Layout(page, fonts)
        box = pdf.Rect(460, 695, 480, 717)
        page.draw_rect(box, color=None, fill=rgb(PALE))
        a.line(">", 467, 710, "Consolas", 12, BLUE)
        page.insert_link({"kind": pdf.LINK_GOTO, "page": n-1, "from": box})
        a.finish()

    a = Layout(doc[INDEX-1], fonts)
    title = "More chapters" if en else "Další kapitoly"
    a.line(title, 39, 67, "SegoeUI-Bold", 27.5, INK)
    jump(a, pdf.Rect(321, 42, 477, 78), 2, "Contents   1–81" if en else "Obsah   1–81", 358, 63)
    hint = ("Choose a chapter. Earlier page totals refer to the edition at the time."
            if en else "Vyber kapitolu. Starší zápatí uvádějí počet stran v tehdejším vydání.")
    a.para(hint, 39, 99, "SegoeUI", 12.5, MUTED, 438, 16)
    rows = old + sections
    for i, (n, name) in enumerate(rows):
        end = rows[i+1][0]-1 if i+1 < len(rows) else TOTAL
        if end == INDEX:
            end -= 1
        y = 148 + 42*i
        a.line(f"{n}–{end}", 39, y, "Consolas", 11.6, INK)
        jump(a, pdf.Rect(37, y-24, 477, y+15), n, name, 111, y)
        a.line(">", 460, y, "Consolas", 12, BLUE)
        a.page.draw_line((39, y+17), (477, y+17), color=rgb(RULE), width=.7)
    jump(a, pdf.Rect(37, 683, 170, 723), 125, "<  125", 39, 710)
    a.line(f"{INDEX} / {TOTAL}", 231, 710, "Consolas", 10.1, INK)
    jump(a, pdf.Rect(360, 683, 477, 723), 127, "127  >", 433, 710)
    a.finish()
    return title


def build(base, source, out):
    if base.resolve() == out.resolve() or source.stem not in ("CS", "EN"):
        raise ValueError("Use EN.md or CS.md and a separate output PDF")
    en = source.stem == "EN"
    chapters = source.read_text(encoding="utf-8").strip().split("\n\n## ")[1:]
    links = re.findall(r"^\| (\d+) \| \[([^\]]+)\]\((https://[^)]+)\)",
                       (HERE / "README.md").read_text(encoding="utf-8"), re.M)
    if len(chapters) != TOTAL-INDEX or [int(n) for n, _, _ in links] != list(range(INDEX+1, TOTAL+1)):
        raise ValueError("Check chapter count and source table order")
    sections = [(n, english if en else czech) for n, english, czech in SECTIONS]
    with pdf.open(base) as doc:
        if len(doc) != INDEX-1 or doc[1].get_text().splitlines()[2] != ("Where to start" if en else "Kde začít"):
            raise ValueError("Expected the matching 125-page edition")
        resources = doc.xref_get_key(doc[71].xref, "Resources")[1]
        fonts = {name.split("+")[1]: Type(doc, xref, ref)
                 for xref, _, _, name, ref, _ in doc[71].get_fonts() if "+" in name}
        for _ in range(INDEX, TOTAL+1):
            page = doc.new_page(width=W, height=H)
            doc.xref_set_key(page.xref, "Resources", resources)
        title = navigation(doc, fonts, en, sections)
        append_bookmarks(doc, title, [], INDEX-1)
        for i, (n, name) in enumerate(sections):
            end = sections[i+1][0] if i+1 < len(sections) else TOTAL+1
            titles = []
            for number in range(n, end):
                pos = number - INDEX - 1
                chapter = chapters[pos]
                titles.append(chapter.splitlines()[0])
                draw(doc[number-1], fonts, chapter, source.stem, number, TOTAL, name,
                     INDEX-1, str(16+i), links[pos][1:])
            append_bookmarks(doc, name, titles, n-1)
        doc.set_metadata(dict(doc.metadata, subject=title+" (2026-12-26)"))
        doc.save(out, no_new_id=True)


if __name__ == "__main__":
    build(*(Path(arg) for arg in sys.argv[1:]))
