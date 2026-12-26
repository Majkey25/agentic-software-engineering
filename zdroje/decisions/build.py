"""Build revision 6 from the 125-page base, decisions and the case studies."""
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
CASES = HERE.parent / "cases"
CASE_INDEX = 163


def jump(layout, rect, target, label, x, y):
    width = layout.line(label, x, y, "SegoeUI-Semibold", 12, BLUE)
    if x + width > rect.x1:
        raise ValueError(f"Navigation label too long: {label}")
    layout.page.insert_link({"kind": pdf.LINK_GOTO, "page": target-1, "from": rect})


def cover(doc, en):
    # This edition of the cover stores the date as a literal in the embedded font.
    old, new = ((b"19 December 2026   /   Revision 5", b"26 December 2026   /   Revision 6")
                if en else (b"19. prosince 2026   /   5. revize", b"26. prosince 2026   /   6. revize"))
    stream, = doc[0].get_contents()
    data = doc.xref_stream(stream)
    if data.count(old) != 1:
        raise ValueError("Unexpected cover in the base PDF")
    doc.update_stream(stream, data.replace(old, new))


def navigation(doc, fonts, en, sections, cases):
    old = [(n, title) for level, title, n in doc.get_toc() if level == 1 and 82 <= n < INDEX]
    if [n for n, _ in old] != [82, 88, 96, 104, 112, 118, 122]:
        raise ValueError("Unexpected chapter order in the base PDF")
    a = Layout(doc[1], fonts)
    label = "More chapters  82–162" if en else "Další kapitoly  82–162"
    jump(a, pdf.Rect(201, 654, 339, 685), INDEX, label, 208, 677)
    label = ("Cases" if en else "Příklady") + f"  163–{len(doc)}"
    jump(a, pdf.Rect(341, 654, 477, 685), CASE_INDEX, label, 355, 677)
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

    title = "More chapters" if en else "Další kapitoly"
    hint = ("Choose a chapter. Earlier page totals refer to the edition at the time."
            if en else "Vyber kapitolu. Starší zápatí uvádějí počet stran v tehdejším vydání.")
    next_title = "Cases from practice" if en else "Příklady z praxe"
    index_page(doc, fonts, en, INDEX, title, hint, old + sections + [(CASE_INDEX, next_title)])
    hint = ("Choose a problem. The footer opens the source. The prompt links to a related page."
            if en else "Vyber problém. V zápatí najdeš zdroj, vedle zadání odkaz na související stránku.")
    index_page(doc, fonts, en, CASE_INDEX, next_title, hint, cases)
    return title, next_title


def index_page(doc, fonts, en, index, title, hint, rows):
    a = Layout(doc[index-1], fonts)
    a.line(title, 39, 67, "SegoeUI-Bold", 27.5, INK)
    jump(a, pdf.Rect(337, 42, 477, 78), 2, "Contents   1–81" if en else "Obsah   1–81", 358, 63)
    a.para(hint, 39, 99, "SegoeUI", 12.5, MUTED, 438, 16)
    step = min(53, 530 // len(rows))
    for i, (n, name) in enumerate(rows):
        end = rows[i+1][0]-1 if i+1 < len(rows) else len(doc)
        if end == INDEX:
            end -= 1
        y = 148 + step*i
        a.line(f"{n}–{end}", 39, y, "Consolas", 11.6, INK)
        jump(a, pdf.Rect(37, y-19, 477, y+14), n, name, 111, y)
        a.line(">", 460, y, "Consolas", 12, BLUE)
        a.page.draw_line((39, y+17), (477, y+17), color=rgb(RULE), width=.7)
    jump(a, pdf.Rect(37, 683, 170, 723), index-1, f"<  {index-1}", 39, 710)
    a.line(f"{index} / {len(doc)}", 231, 710, "Consolas", 10.1, INK)
    jump(a, pdf.Rect(360, 683, 477, 723), index+1, f"{index+1}  >", 433, 710)
    a.finish()


def read_chapters(path, index, sections):
    chapters = path.read_text(encoding="utf-8").strip().split("\n\n## ")[1:]
    links = re.findall(r"^\| (\d+) \| \[([^\]]+)\]\((https://[^)]+)\)",
                       path.with_name("README.md").read_text(encoding="utf-8"), re.M)
    end = index + len(chapters)
    if [int(n) for n, _, _ in links] != list(range(index+1, end+1)):
        raise ValueError(f"Check chapter count and source table order for {path}")
    starts = [n for n, _ in sections]
    if not starts or starts[0] != index+1 or starts != sorted(set(starts)) or starts[-1] > end:
        raise ValueError(f"Check section start pages for {path}")
    return chapters, links


def build(base, source, out):
    if base.resolve() == out.resolve() or source.stem not in ("CS", "EN"):
        raise ValueError("Use EN.md or CS.md and a separate output PDF")
    en = source.stem == "EN"
    sections = [(n, english if en else czech) for n, english, czech in SECTIONS]
    case_titles = re.findall(r"^\| (\d+)–(\d+) \| ([^|]+) \| ([^|]+) \|$",
                             (CASES / "README.md").read_text(encoding="utf-8"), re.M)
    cases = [(int(n), english if en else czech) for n, _, english, czech in case_titles]
    chapters, links = read_chapters(source, INDEX, sections)
    if INDEX + len(chapters) != CASE_INDEX-1:
        raise ValueError("Expected 36 exercises before the case studies")
    examples, sources = read_chapters(CASES / source.name, CASE_INDEX, cases)
    ends = [int(last) for _, last, _, _ in case_titles]
    if ends != [n-1 for n, _ in cases[1:]] + [CASE_INDEX+len(examples)]:
        raise ValueError("Check chapter end pages in the case study index")
    if len(cases) > 15:
        raise ValueError("Too many rows for one case study index page")
    with pdf.open(base) as doc:
        if len(doc) != INDEX-1 or doc[1].get_text().splitlines()[2] != ("Where to start" if en else "Kde začít"):
            raise ValueError("Expected the matching 125-page edition")
        resources = doc.xref_get_key(doc[71].xref, "Resources")[1]
        fonts = {name.split("+")[1]: Type(doc, xref, ref)
                 for xref, _, _, name, ref, _ in doc[71].get_fonts() if "+" in name}
        cover(doc, en)
        for _ in range(INDEX, CASE_INDEX+len(examples)+1):
            page = doc.new_page(width=W, height=H)
            doc.xref_set_key(page.xref, "Resources", resources)
        first, second = navigation(doc, fonts, en, sections, cases)
        section_id = 16
        for title, index, groups, texts, refs in (
                (first, INDEX, sections, chapters, links),
                (second, CASE_INDEX, cases, examples, sources)):
            append_bookmarks(doc, title, [], index-1)
            for i, (n, name) in enumerate(groups):
                end = groups[i+1][0] if i+1 < len(groups) else index+len(texts)+1
                titles = []
                for number in range(n, end):
                    pos = number - index - 1
                    chapter = texts[pos]
                    titles.append(chapter.splitlines()[0])
                    try:
                        draw(doc[number-1], fonts, chapter, source.stem, number, len(doc),
                             name, index-1, str(section_id), refs[pos][1:])
                    except (KeyError, ValueError) as error:
                        raise ValueError(f"Page {number} ({titles[-1]}): {error}") from error
                append_bookmarks(doc, name, titles, n-1)
                section_id += 1
        doc.set_metadata(dict(doc.metadata, subject="Revision 6 (2026-12-26)"))
        doc.save(out, no_new_id=True)


if __name__ == "__main__":
    build(*(Path(arg) for arg in sys.argv[1:]))
