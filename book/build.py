"""Build the two editions from their chapter files. Run with Python 3.12."""
from dataclasses import dataclass, replace
from functools import lru_cache
from pathlib import Path
import re
import pymupdf as pdf

ROOT = Path(__file__).resolve().parent
REPO = "https://github.com/Majkey25/agentic-software-engineering"
WEB = "https://majkey25.github.io/agentic-software-engineering"
EDITION = "7.6"
INK, TEAL, DIM, RULE, PALE, WHITE = [
    pdf.sRGB_to_pdf(c) for c in (0x152643, 0x006960, 0x42546B, 0xCCDAD9, 0xEBF6F3, 0xFFFFFF)
]
W, H, L = 595, 842, 46
R = W - L
FONTS = [pdf.Font(f) for f in ("figo", "figbo", "fimo")]


@dataclass
class Lesson:
    chapter: str
    file: str
    title: str
    blocks: list[str]
    urls: list[tuple[str, str]]
    related: str
    continuation: str = ""

    @property
    def key(self):
        return self.title.split()[0]


def read(lang):
    lessons = []
    for path in sorted((ROOT / lang).glob("[0-9][0-9].md")):
        name, *sections = path.read_text(encoding="utf-8").split("\n## ")
        for n, section in enumerate(sections, 1):
            # Keep one GitHub copy button for a long prompt spanning two PDF pages.
            lines, continuation = [], ""
            parts = re.split(r"(?ms)^```text\n(.+?)\n```$", section)
            for i, part in enumerate(parts):
                if i % 2 == 0:
                    lines.extend(s for s in part.splitlines() if s)
                elif "\n\n" in part:
                    assert not continuation and i == len(parts)-2, 'Only the last prompt can span pages'
                    breaks = [m.start() for m in re.finditer("\n\n", part)]
                    cut = min(breaks, key=lambda x: abs(2*x - len(part)))
                    lines.append("> " + part[:cut])
                    continuation = "> " + part[cut+2:]
                else:
                    lines.append("> " + " ".join(part.splitlines()))
            title, *blocks, related, links = lines
            assert title.startswith(f"{int(path.stem)}.{n} ")
            assert blocks[-1].startswith("> "), title
            related = re.search(r"\[(\d+\.\d+) ", related)[1]
            urls = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", links)
            assert urls, title
            lessons.append(Lesson(name.splitlines()[0][2:], path.name, title,
                                  blocks, urls, related, continuation))
    return lessons


@lru_cache(maxsize=60000)
def advance(t, face):
    return FONTS[face].text_length(t, fontsize=1)


def width(t, size, face=0):
    return advance(t, face)*size


def wrap(t, size, face, room):
    lines, line = [], []
    space = advance(" ", face)
    length = 0.0
    for word in t.split():
        word_length = advance(word, face)
        trial = length + (space if line else 0) + word_length
        if trial * size > room:
            assert line and word_length * size <= room, word
            lines.append(" ".join(line))
            line = [word]
            length = word_length
        else:
            line.append(word)
            length = trial
    return lines + [" ".join(line)]


class Book:
    def __init__(self, lang):
        self.lang = lang
        self.lessons = read(lang)
        self.pages, self.n = {}, 4
        for lesson in self.lessons:
            self.pages[lesson.key] = self.n
            self.n += 2 if lesson.continuation else 1
        self.by_key = {l.key: l for l in self.lessons}
        self.doc = pdf.open()
        blank = self.doc.new_page(width=W, height=H)
        for i, f in enumerate(FONTS):
            blank.insert_font(fontname=f"F{i}", fontbuffer=f.buffer)
        for _ in range(1, self.n):
            self.doc.fullcopy_page(0)
        self.fits = []

    def tr(self, cs, en):
        return cs if self.lang == "CS" else en

    def open(self, number):
        self.page = self.doc[number - 1]

    def rect(self, x, y, r, b, color):
        self.page.draw_rect((x, y, r, b), color=None, fill=color)

    def link(self, area, dest):
        if isinstance(dest, int):
            target = dict(kind=pdf.LINK_GOTO, page=dest-1, to=pdf.Point(0, 0))
        else:
            target = dict(kind=pdf.LINK_URI, uri=dest)
        self.page.insert_link({"from": pdf.Rect(area), **target})

    def put(self, x, y, t, size, face=0, color=INK, link=None, right=False):
        w = width(t, size, face)
        if right:
            x -= w
        if x < 0 or x+w > W-5:
            raise ValueError(f"{self.page.number+1} {x} {w} {t}")
        self.page.insert_text((x, y), t, fontname=f"F{face}", fontsize=size, color=color)
        if link:
            self.link((x, y-size-1, x+w, y+3), link)
        return x+w

    def frame(self, name):
        self.put(L, 42, name, 11, 1, TEAL)
        self.put(R, 42, self.tr("Obsah", "Contents"), 11, 1, TEAL, 2, True)
        self.rect(L, 53, R, 54, RULE)

    def footer(self):
        p = self.page.number+1
        self.rect(L, 790, R, 791, RULE)
        self.put(L, 811, self.tr("Zpět", "Back"), 10, 1, TEAL, p-1)
        self.put(W/2-16, 811, f"{p} / {self.n}", 10, 0, DIM)
        self.put(R, 811, self.tr("Dál", "Next") if p < self.n else self.tr("Začátek", "Start"),
                 10, 1, TEAL, p+1 if p < self.n else 1, True)

    def cover(self):
        self.open(1)
        self.rect(0, 0, W, H, INK)
        mint = pdf.sRGB_to_pdf(0x71E5C5)
        self.put(L, 61, "AGENTIC SOFTWARE ENGINEERING", 12, 1, mint)
        self.put(R, 61, f"{EDITION}    /    {self.lang}", 12, 1, WHITE, right=True)
        for i, line in enumerate(self.tr(("Jak pracuji", "s AI agenty"), ("How I work", "with AI agents"))):
            self.put(L-2, 222+i*66, line, 55, 1, WHITE)
        self.put(L, 350, self.tr("Od prvního testu po vydání opravy", "From a first test to a verified release"),
                 20, 0, WHITE)
        self.put(L, 387, self.tr("Čísla ve cvičeních jsou ilustrační, pokud u nich neuvádím zdroj.",
                                 "Exercise figures are illustrative unless attributed."), 12, 0, WHITE)
        self.rect(L, 466, R, 467, DIM)
        for i, (dest, label) in enumerate([(4, self.tr("Vyzkoušet první úlohu", "Try the first exercise")),
                                          (2, self.tr("Procházet kapitoly", "Browse chapters")),
                                          (3, self.tr("Najít konkrétní postup", "Find a task"))]):
            y = 505+i*57
            self.put(L, y, label, 17, 1, WHITE)
            self.put(R, y, f"{dest:02}", 17, 1, mint, right=True)
            self.rect(L, y+18, R, y+19, DIM)
            self.link((L, y-25, R, y+17), dest)
        self.put(L, 766, "Matěj Teplý", 17, 1, WHITE)
        self.put(R, 766, "GitHub", 14, 1, mint, REPO, True)
        self.put(R-width("GitHub", 14, 1)-24, 766, self.tr("Číst na webu", "Read online"), 14, 1, mint,
                 f"{WEB}/{self.lang.lower()}/", True)

    def contents(self):
        self.open(2)
        self.frame("AGENTIC SOFTWARE ENGINEERING")
        self.put(L, 106, self.tr("Obsah", "Contents"), 31, 1)
        self.put(L, 141, self.tr("Začni na straně 4. Pokud řešíš konkrétní problém, vyber si úkol na straně 3.",
                                 "Start on page 4. If you have a problem in mind, choose a task on page 3."),
                 12, 0, DIM, 3)
        rows = [(self.tr("Podle úkolu", "Find a task"), 3)]
        rows += [(l.chapter, self.pages[l.key]) for l in self.lessons if l.key.endswith(".1")]
        rows += [(self.tr("O zdrojích a příkladech", "Sources and examples"), self.n)]
        for i, (name, p) in enumerate(rows):
            y = 185 + 37*i
            self.put(L, y, name, 15, 1 if i in (0, 15) else 0)
            self.put(R, y, str(p), 14, 1, TEAL, right=True)
            self.rect(L, y+11, R, y+11.7, RULE)
            self.link((L, y-20, R, y+10), p)

        self.footer()

    def tasks(self):
        self.open(3)
        self.frame(self.tr("Podle úkolu", "Find a task"))
        self.put(L, 106, self.tr("Co potřebuješ udělat?", "What do you need to do?"), 29, 1)
        tasks = (ROOT / self.lang / "tasks.md").read_text(encoding="utf-8")
        for i, s in enumerate(line for line in tasks.splitlines() if line.startswith("- ")):
            label, route = s[2:].split(" · ", 1)
            y = 143 + i*50
            self.put(L, y, label, 14, 1)
            x = L
            for key, name in re.findall(r"\[(\d+\.\d+) ([^\]]+)\]", route):
                x = self.put(x, y+21, name+"  "+str(self.pages[key]), 11.4, 0, TEAL, self.pages[key])+21
            assert x < R+22, label
            self.rect(L, y+33, R, y+33.6, RULE)
        assert i == 12 and y+34 < 790
        self.footer()

    def lesson(self, lesson, part=1):
        self.open(self.pages[lesson.key]+part-1)
        self.frame(lesson.chapter)
        self.put(L, 93, lesson.key, 15, 1, TEAL)
        title = lesson.title.split(" ", 1)[1]
        if lesson.continuation:
            title += f"  ({part}/2)"
            if part == 2:
                lesson = replace(lesson, blocks=[lesson.continuation])
        size = min(24, (R-L-63)/width(title, 1, 1))
        if size < 16:
            raise ValueError(title)
        self.put(L+62, 94, title, size, 1)
        related = self.by_key[lesson.related]
        y = 767
        prefix = self.tr("Souvisí", "Related")
        labels, x = [[]], L+57
        for label, url in lesson.urls:
            if x+width(label, 9.5) > R:
                labels.append([])
                x = L+57
            labels[-1].append((label, url))
            x += width(label, 9.5)+14
        y -= 13*len(labels)+7
        floor = y-32
        self.rect(L, y-18, R, y-17.35, RULE)
        for pt in range(138, 108, -2):
            s = pt / 10
            if self.compose(lesson, s, floor, False):
                self.fits.append((s, lesson.key))
                self.compose(lesson, s, floor, True)
                break
        else:
            raise ValueError("Body too long: "+lesson.title)
        self.put(L, y, self.tr("Zdroje", "Sources"), 10, 1, DIM)
        for i, row in enumerate(labels):
            x = L+57
            for label, url in row:
                x = self.put(x, y+i*13, label, 9.5, 0, TEAL, url)+14
        y = 767
        self.put(L, y, prefix, 10, 1, DIM)
        self.put(L+57, y, related.title, min(10.5, 365/width(related.title, 1, 1)), 1, TEAL, self.pages[related.key])
        self.put(R, y, self.tr("Strana ", "Page ")+str(self.pages[related.key]), 10, 1, TEAL,
                 self.pages[related.key], True)
        self.footer()

    def compose(self, lesson, s, floor, draw):
        y = 125
        box = 0
        paired = any(line.startswith("> ") for line in lesson.blocks[:-1])
        for i, raw in enumerate(lesson.blocks):
            if raw.startswith("| "):
                if raw.startswith("| ---"):
                    continue
                header = lesson.blocks[i+1].startswith("| ---")
                cells = [cell.strip() for cell in raw.strip("|").split("|")]
                face, size = int(header), s*.94
                # Give the first column room for the name of the trial.
                ends = (L+7, R-200, R-101, R-7)
                limits = (R-L-310, 94, 94, 89)
                for j, (cell, x) in enumerate(zip(cells, ends, strict=True)):
                    if width(cell, size, face) > limits[j]:
                        return False
                    if draw:
                        self.put(x, y, cell, size, face, TEAL if header else INK, right=j>0)
                if draw:
                    self.rect(L, y+5, R, y+5.6, RULE)
                y += s*1.52
                continue
            heading = raw.startswith("### ")
            prompt = raw.startswith("> ")
            command = raw.startswith(chr(96))
            checklist = raw.startswith("- [ ] ")
            face = 1 if heading or checklist else 2 if command else 0
            text = raw.removeprefix("### ").removeprefix("> ").removeprefix("- [ ] ").strip().strip(chr(96))
            x = L + (16 if prompt else 24 if checklist else 0)
            size = s * (1.13 if heading else 1.075 if not i and not prompt else .89 if command else 1)
            lines = [line for p in text.splitlines()
                     for line in wrap(p, size, face, R-x-(16 if prompt else 0))]
            if prompt:
                height = (len(lines)*1.35 - lines.count(""))*s+40
                top = y+5 if paired or lesson.continuation else floor-height
                if y+5+height > floor:
                    return False
                if draw:
                    self.rect(L, top, R, top+height, PALE)
                    self.rect(L, top, L+3, top+height, TEAL)
                    label = self.tr("Zadání pro agenta", "Prompt for the agent")
                    if lesson.continuation:
                        label += self.tr("  ·  Pošli obě části najednou", "  ·  Send both parts together")
                    self.put(x, top+18, label, 10, 1, TEAL)
                y = top+25+s
            elif heading or checklist:
                y += .8*s
            if draw and checklist:
                box += 1
                w = pdf.Widget()
                w.field_type = pdf.PDF_WIDGET_TYPE_CHECKBOX
                w.field_name = f"day{box}"
                w.field_label = text
                w.rect = pdf.Rect(L, y-12, L+15, y+3)
                w.border_color, w.border_width = TEAL, 1
                w.text_color, w.fill_color = TEAL, WHITE
                self.page.add_widget(w)
            for line in lines:
                if not line:
                    y += .35*s
                    continue
                if draw:
                    self.put(x, y, line, size, face, TEAL if heading or command else INK)
                y += size*1.35
            if prompt:
                y = top+height+1.9*s
            elif not heading:
                y += .38*s
        return True

    def credits(self):
        self.open(self.n)
        self.frame(f"MATĚJ TEPLÝ    /    {EDITION}")
        self.put(L, 106, self.tr("O zdrojích a příkladech", "Sources and examples"), 28, 1)
        y = 133
        notes = (ROOT / self.lang / "credits.md").read_text(encoding="utf-8")
        for line in notes.splitlines():
            if line.startswith("# ") or not line:
                continue
            if line.startswith("## "):
                self.put(L, y+13, line[3:], 15, 1, TEAL)
                y += 37
            elif line.startswith("["):
                name, url = re.fullmatch(r"\[(.+)\]\((.+)\)", line).groups()
                self.put(L, y, name, 12, 1, TEAL, url)
                y += 25
            else:
                for t in wrap(line, 12.5, 0, R-L):
                    self.put(L, y, t, 12.5)
                    y += 17
                y += 12
        assert y < 799, y
        self.footer()

    def save(self):
        name = self.tr("Jak pracuji s AI agenty", "How I work with AI agents")
        self.doc.set_metadata(dict(title=name, author="Matěj Teplý", subject=f"Agentic Software Engineering {EDITION}"))
        self.doc.set_language(self.tr("cs-CZ", "en"))
        self.cover()
        self.contents()
        self.tasks()
        outline = [[1, name, 1], [1, self.tr("Obsah", "Contents"), 2],
                   [1, self.tr("Podle úkolu", "Find a task"), 3]]
        for l in self.lessons:
            if l.key.endswith(".1"):
                outline.append([1, l.chapter, self.pages[l.key]])
            outline.append([2, l.title, self.pages[l.key]])
            self.lesson(l)
            if l.continuation:
                self.lesson(l, 2)
        self.credits()
        outline.append([1, self.tr("O zdrojích a příkladech", "Sources and examples"), self.n])
        self.doc.set_toc(outline)
        path = ROOT.parent / "output" / "pdf" / f"Agentic-Software-Engineering-{self.lang}.pdf"
        self.doc.save(path, garbage=4, deflate=True, no_new_id=True, use_objstms=1)
        self.doc.close()
        check = pdf.open(path)
        assert [x[:3] for x in check.get_toc()] == outline
        for lesson in self.lessons:
            if lesson.continuation:
                page = self.pages[lesson.key]-1
                for offset, block in enumerate((lesson.blocks[-1], lesson.continuation)):
                    text = check[page+offset].get_text()
                    assert " ".join(block[2:].split()) in " ".join(text.split()), lesson.title
        boxes, links = [], 0
        for p in check:
            words = p.get_text()
            assert "\ufffd" not in words and words.strip(), p.number+1
            if p.number:
                assert f"{p.number+1} / {self.n}" in words
            boxes.extend(w.field_name for w in p.widgets())
            for l in p.get_links():
                if l["kind"] == pdf.LINK_GOTO:
                    assert 0 <= l["page"] < self.n
                else:
                    assert l.get("uri", "").startswith("https://"), l
                links += 1
        assert boxes == [f"day{i}" for i in range(1, 6)], boxes
        print(self.lang, self.n, "pages,", links, "links,", len(outline), "bookmarks.",
              "Smallest type in body:", min(self.fits))
        check.close()


if __name__ == "__main__":
    cs, en = Book("CS"), Book("EN")
    assert cs.pages == en.pages
    for a, b in zip(cs.lessons, en.lessons, strict=True):
        assert a.related == b.related and a.urls == b.urls
    for book in (cs, en):
        book.save()
