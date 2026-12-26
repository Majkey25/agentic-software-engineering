"""Append the matching bilingual supplement to an earlier guide edition.

Usage: python append.py REVISION_5.pdf EN.md OUTPUT.pdf  (or CS.md)
Requires PyMuPDF. Reuse the base's embedded font subsets; no system fonts needed.
"""
from pathlib import Path
import re
import sys
import pymupdf as pdf

INK, MUTED, BLUE, TEAL = "122133", "48596d", "234fc2", "00665b"
PALE, RULE = "ebf1ff", "d6dfe8"
VIDEO = "https://youtu.be/vndWIXZtD1A"
PLAYBOOK_SOURCES = (
    "oOSVfJ3PUIs?t=504", "8m89zd891xo?t=653", "8m89zd891xo?t=2260",
    "z2m8RI1upl4?t=175", "5Bmp9cz1JN8?t=220", "ezKv7ToxU60?t=1182",
    "q1D90-uGvBg?t=1785", "m-B3jIMMmUE?t=780",
)
DESIGN_SOURCES = (
    "0oXOOlqVu5M?t=852", "e1snsuY4lTI?t=1500", "XR8DKGE-fMM?t=570",
    "TFCDWrEBaFM?t=344", "xq0eB8vxeqk?t=663", "TKlOCjLMNtw?t=480",
    "NvVbCqDgfCs?t=1860", "TWoS5Nmyoc8?t=419",
)
OPERATIONS_SOURCES = (
    "vndWIXZtD1A?t=400", "8m89zd891xo?t=500", "e1snsuY4lTI?t=2100",
    "Jf54k7tFeEc?t=930", "FHGfSjDGUIw?t=400", "-XWSJM-Ue-o?t=480",
)
LAB_SOURCES = (
    "DkNUoPbqdQ4?t=300", "8m89zd891xo?t=2260",
    "vndWIXZtD1A?t=2060", "TFCDWrEBaFM?t=920",
)
RECOVERY_SOURCES = (
    "B8VvqTBBnYE?t=1733", "2cVnzx6ztJo?t=593",
    "UJMrCTgJi0I?t=861", "UJMrCTgJi0I?t=1101",
)
W, H = 516, 732


def rgb(code):
    return tuple(int(code[i:i + 2], 16) / 255 for i in (0, 2, 4))


class Type:
    """One font already in the PDF: map Unicode to its subset codes and widths."""
    def __init__(self, doc, xref, name):
        self.name = name
        unicode_ref = int(doc.xref_get_key(xref, "ToUnicode")[1].split()[0])
        cmap = doc.xref_stream(unicode_ref).decode("ascii")
        self.codes = {chr(int(u, 16)): int(c, 16)
                      for c, u in re.findall(r"<(..)> <(....)>", cmap) if u != "0000"}
        widths = doc.xref_get_key(xref, "Widths")[1].strip("[]").split()
        self.widths = list(map(float, widths))

    def width(self, text, size):
        return sum(self.widths[self.codes[ch]] for ch in text) * size / 1000


class Layout:
    def __init__(self, page, fonts):
        self.page, self.fonts, self.commands = page, fonts, []

    def line(self, text, x, y, role, size, color):
        font = self.fonts[role]
        data = bytes(font.codes[ch] for ch in text).hex()
        fill = " ".join(f"{n:.5f}" for n in rgb(color))
        self.commands.append(f"BT /{font.name} {size} Tf {fill} rg "
                             f"1 0 0 1 {x:.2f} {H-y:.2f} Tm <{data}> Tj ET")
        return font.width(text, size)

    def para(self, text, x, y, role, size, color, width, leading):
        line = ""
        for word in text.split():
            candidate = (line + " " + word).strip()
            if self.fonts[role].width(candidate, size) > width and line:
                self.line(line, x, y, role, size, color)
                y += leading
                line = word
            else:
                line = candidate
        if self.fonts[role].width(line, size) > width:
            raise ValueError(f"Unbreakable line: {line}")
        self.line(line, x, y, role, size, color)
        return y + leading

    def finish(self):
        doc = self.page.parent
        obj = doc.get_new_xref()
        doc.update_object(obj, "<<>>")
        doc.update_stream(obj, "\n".join(self.commands).encode("ascii"))
        doc.xref_set_key(self.page.xref, "Contents",
                         "[" + " ".join(f"{x} 0 R" for x in self.page.get_contents() + [obj]) + "]")


def draw(page, fonts, chapter, lang, number, total, section, start,
         section_number=None, source=None):
    en = lang == "EN"
    title, lead, *rest = chapter.split("\n\n")
    a = Layout(page, fonts)
    page.draw_rect((39, 17, 65, 37), color=None, fill=rgb(PALE))
    if section_number is None:
        section_number = {81: "09", 87: "10", 95: "11", 103: "12", 111: "13", 117: "14", 121: "15"}[start]
    a.line(section_number, 46, 31, "Consolas", 10.9, BLUE)
    a.line(section, 74, 31, "SegoeUI-Semibold", 11.3, MUTED)
    a.line("Contents" if en else "Obsah", 429, 31, "SegoeUI-Semibold", 10.2, BLUE)
    page.insert_link({"kind": pdf.LINK_GOTO, "page": start if source else 1, "from": pdf.Rect(403, 15, 477, 39)})
    y = a.para(title, 38, 78, "SegoeUI-Bold", 27.5, INK, 440, 32) + 1
    y = a.para(lead, 39, y, "SegoeUI-Semibold", 15, INK, 438, 19.8) + 13
    for block in rest:
        if source and block.startswith("#### "):
            header, prompt = block.split("\n", 1)
            label, related = header[5:].split(" / ", 1)
            target = int(related.split()[-1])
            if not 1 <= target <= total or target == number:
                raise ValueError(f"Invalid related page {target} on page {number}")
            y += 14
            a.line(label, 39, y, "SegoeUI-Semibold", 13.4, INK)
            a.line(related, 390, y, "SegoeUI-Semibold", 11.4, BLUE)
            page.insert_link({"kind": pdf.LINK_GOTO, "page": target-1,
                              "from": pdf.Rect(384, y-14, 477, y+5)})
            y = a.para(prompt, 39, y+21, "SegoeUI", 13, MUTED, 438, 17.5)
        elif block.startswith("### "):
            label, body = block.split("\n", 1)
            y = a.para(label[4:], 39, y, "SegoeUI-Semibold", 14.1, TEAL, 438, 19) + 1
            y = a.para(body, 39, y, "SegoeUI", 13.4, INK, 438, 17.95) + 11
        elif block.startswith("> "):
            page.draw_line((40, y-4), (52, y-4), color=rgb(TEAL), width=1.2)
            for h in (-8, 0):
                page.draw_line((48, y+h), (52, y-4), color=rgb(TEAL), width=1.2)
            y = a.para(block[2:], 63, y, "SegoeUI-Semibold", 13.3, TEAL, 414, 17.82)
        else:
            raise ValueError(block)
    if y > 681:
        raise ValueError(f"Page {number} overflows ({y:.1f} pt): {title}")
    page.draw_line((39, 685), (477, 685), color=rgb(RULE), width=.7)
    if source:
        label, url = source
        width = a.line(label, 39, 710, "SegoeUI-Semibold", 10.1, BLUE)
        if width > 320:
            raise ValueError(f"Source label too wide on page {number}")
        page.insert_link({"kind": pdf.LINK_URI, "from": pdf.Rect(38, 692, 42+width, 720), "uri": url})
        a.line(f"{number} / {total}", 400, 710, "Consolas", 10.1, INK)
    else:
        legacy_source(page, a, start, number, total, en)
    for x, dest, mark in ((373, number-2, "<"), (455, number, ">")):
        if dest < total:
            page.draw_rect((x, 695, x+22, 717), color=None, fill=rgb(PALE))
            a.line(mark, x+7, 710, "Consolas", 12, BLUE)
            page.insert_link({"kind": pdf.LINK_GOTO, "from": pdf.Rect(x, 695, x+22, 717), "page": dest})
    a.finish()


def legacy_source(page, a, start, number, total, en):
    a.line("Source: Theo (video)" if en else "Zdroj: Theo (video)", 39, 710,
           "SegoeUI-Semibold", 10.1, BLUE)
    video = VIDEO + ("?t=2060" if start == 87 and number in (88, 89, 90) else "")
    if start == 95:
        video = "https://youtu.be/" + PLAYBOOK_SOURCES[number - start - 1]
    if start == 103:
        video = "https://youtu.be/" + DESIGN_SOURCES[number - start - 1]
    if start == 111:
        video = "https://youtu.be/" + OPERATIONS_SOURCES[number - start - 1]
    if start == 117:
        video = "https://youtu.be/" + LAB_SOURCES[number - start - 1]
    if start == 121:
        video = "https://youtu.be/" + RECOVERY_SOURCES[number - start - 1]
    page.insert_link({"kind": pdf.LINK_URI, "from": pdf.Rect(38, 692, 143, 720), "uri": video})
    a.line(f"{number} / {total}", 404, 710, "Consolas", 11, INK)


def append_bookmarks(doc, section, titles, start):
    """Extend the existing outline without rebuilding destinations or open states."""
    root = int(doc.xref_get_key(doc.pdf_catalog(), "Outlines")[1].split()[0])
    last = int(doc.xref_get_key(root, "Last")[1].split()[0])
    group, *children = [doc.get_new_xref() for _ in range(1 + len(titles))]
    ref = lambda obj: f"{obj} 0 R"
    dest = lambda i: f"[{ref(doc[i].xref)} /Fit]"
    subtree = (f"/First {ref(children[0])} /Last {ref(children[-1])} "
               f"/Count {-len(titles)}" if children else "")
    doc.update_object(group, f"<< /Title {pdf.get_pdf_str(section)} /Dest {dest(start)} "
                      f"/Parent {ref(root)} /Prev {ref(last)} {subtree} >>")
    doc.xref_set_key(last, "Next", ref(group))
    doc.xref_set_key(root, "Last", ref(group))
    doc.xref_set_key(root, "Count", str(int(doc.xref_get_key(root, "Count")[1]) + 1))
    for i, (child, title) in enumerate(zip(children, titles)):
        links = (f"/Prev {ref(children[i-1])} " if i else "") + (
            f"/Next {ref(children[i+1])}" if i+1 < len(children) else "")
        doc.update_object(child, f"<< /Parent {ref(group)} /Title {pdf.get_pdf_str(title)} "
                          f"/Dest {dest(start+i)} {links} >>")


def main(base, source, out):
    if base.resolve() == out.resolve():
        raise ValueError("Write to a different file from the original edition")
    pages = source.read_text(encoding="utf-8").strip().split("\n\n## ")[1:]
    lang = source.stem
    with pdf.open(base) as doc:
        start = len(doc)
        layouts = {81: (6, "Field notes", "Poznámky z praxe"),
                   87: (8, "Workshop", "Dílna pro práci s agenty"),
                   95: (8, "From the brief to the result", "Od zadání k výsledku"),
                   103: (8, "From design to evidence", "Od návrhu k důkazu"),
                   111: (6, "Everyday operations", "Každodenní provoz s agenty"),
                   117: (4, "Workshop drills", "Dílenské zkoušky"),
                   121: (4, "Recovery and control", "Oprava postupu a kontrola")}
        if start not in layouts or lang not in {"CS", "EN"}:
            raise ValueError("Unexpected base edition or language")
        count, section_en, section_cs = layouts[start]
        if len(pages) != count:
            raise ValueError(f"Expected {count} new pages for this base")
        section = section_en if lang == "EN" else section_cs
        resources = doc.xref_get_key(doc[71].xref, "Resources")[1]
        fonts = {name.split("+", 1)[-1]: Type(doc, xref, ref)
                 for xref, _, _, name, ref, _ in doc[71].get_fonts() if "+" in name}
        for _ in pages:
            doc.new_page(width=W, height=H)
        for i, chapter in enumerate(pages, start):
            doc.xref_set_key(doc[i].xref, "Resources", resources)
            draw(doc[i], fonts, chapter, lang, i+1, len(doc), section, start)
        append_bookmarks(doc, section, [part.splitlines()[0] for part in pages], start)
        doc.set_metadata(dict(doc.metadata, subject="Revision 5 + "+section+" (2026-12-25)"))
        doc.save(out, no_new_id=True)


if __name__ == "__main__":
    main(*(Path(arg) for arg in sys.argv[1:]))
