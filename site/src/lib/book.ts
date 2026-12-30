import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { Marked, type Tokens } from 'marked';
import cs from '../data/cs.json';
import en from '../data/en.json';
import { strings, type Lang } from './i18n';

const ROOT = resolve(process.cwd(), '..');
const REPO = 'https://github.com/Majkey25/agentic-software-engineering';
const pdf = { cs, en };

export interface Link {
  label: string;
  href: string;
}

export interface Lesson {
  key: string;
  slug: string;
  title: string;
  page: number;
  chapter: number;
  html: string;
  summary: string;
  related: Link;
  sources: Link[];
}

export interface Chapter {
  number: number;
  title: string;
  page: number;
  lessons: Lesson[];
}

export interface Book {
  pages: number;
  edition: string;
  chapters: Chapter[];
  lessons: Lesson[];
  tasks: { label: string; links: (Link & { page: number })[] }[];
}

const base = import.meta.env.BASE_URL;
export const home = (lang: Lang) => `${base}${lang}/`;
export const pdfFile = (lang: Lang) =>
  `${base}Agentic-Software-Engineering-${lang.toUpperCase()}.pdf`;
const slugOf = (key: string) => key.replace('.', '-');

const read = (lang: Lang, file: string) =>
  readFileSync(resolve(ROOT, 'book', lang.toUpperCase(), file), 'utf8').replaceAll('\r\n', '\n');

const escape = (text: string) =>
  text
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;');

/** Point links between chapter files at the lesson pages and everything else at GitHub. */
function resolveHref(lang: Lang, href: string): string {
  if (/^https?:/.test(href)) return href;
  const lesson = /^(\d\d)\.md#(\d+)-/.exec(href);
  if (lesson) {
    const chapter = String(Number(lesson[1]));
    return `${home(lang)}${chapter}-${lesson[2].slice(chapter.length)}/`;
  }
  return new URL(href, `${REPO}/blob/main/book/${lang.toUpperCase()}/`).href;
}

function renderer(lang: Lang) {
  const t = strings[lang];
  const marked = new Marked();
  const prompt = (text: string) =>
    `<figure class="prompt"><figcaption>${t.prompt}<button type="button" data-copy>${t.copy}</button></figcaption>` +
    `<div>${text
      .trim()
      .split(/\n{2,}/)
      .map((p) => `<p>${escape(p)}</p>`)
      .join('')}</div></figure>`;
  let day = 0;
  marked.use({
    renderer: {
      heading({ tokens, depth }: Tokens.Heading) {
        return `<h${depth - 1}>${this.parser.parseInline(tokens)}</h${depth - 1}>`;
      },
      link({ href, tokens }: Tokens.Link) {
        return `<a href="${escape(resolveHref(lang, href))}">${this.parser.parseInline(tokens)}</a>`;
      },
      blockquote({ text }: Tokens.Blockquote) {
        return prompt(text);
      },
      code({ text, lang: language }: Tokens.Code) {
        return language === 'text'
          ? prompt(text)
          : `<pre tabindex="0"><code>${escape(text)}</code></pre>`;
      },
      table(token: Tokens.Table) {
        const row = (cells: Tokens.TableCell[], tag: 'th' | 'td') =>
          `<tr>${cells.map((c) => `<${tag}${tag === 'th' ? ' scope="col"' : ''}>${this.parser.parseInline(c.tokens)}</${tag}>`).join('')}</tr>`;
        return `<div class="table" tabindex="0"><table><thead>${row(token.header, 'th')}</thead><tbody>${token.rows
          .map((r) => row(r, 'td'))
          .join('')}</tbody></table></div>`;
      },
      listitem(item: Tokens.ListItem) {
        if (!item.task) return `<li>${this.parser.parse(item.tokens)}</li>`;
        day += 1;
        const label = item.text.replace(/^\[[ x]\]\s*/, '');
        return `<li class="task"><label><input type="checkbox" data-check="day${day}"> ${escape(label)}</label></li>`;
      },
    },
  });
  return (markdown: string) => {
    day = 0;
    return marked.parse(markdown, { async: false });
  };
}

function parseLinks(lang: Lang, line: string): Link[] {
  return [...line.matchAll(/\[([^\]]+)\]\(([^)]+)\)/g)].map(([, label, href]) => ({
    label,
    href: resolveHref(lang, href),
  }));
}

function load(lang: Lang): Book {
  const { toc, pages, edition } = pdf[lang];
  const pageOf = new Map(
    toc.filter((e) => e.level === 2).map((e) => [e.title.split(' ')[0], e.page]),
  );
  const render = renderer(lang);
  const chapters = Array.from({ length: 14 }, (_, i): Chapter => {
    const file = `${String(i + 1).padStart(2, '0')}.md`;
    const [head, ...sections] = read(lang, file).split('\n## ');
    const lessons = sections.map((section): Lesson => {
      const [title, ...rest] = section.trim().split('\n');
      const [key] = title.split(' ');
      const page = pageOf.get(key);
      const from = rest.findIndex((l) => /^\*\*(Souvisí|Related)\*\*/.test(l));
      const [related] = parseLinks(lang, rest[from] ?? '');
      const sources = parseLinks(lang, rest.find((l) => /^\*\*(Zdroje|Sources)\*\*/.test(l)) ?? '');
      if (!page || !related || !sources.length)
        throw new Error(`Incomplete lesson ${lang} ${title}`);
      const body = rest.slice(0, from).join('\n').trim();
      return {
        key,
        slug: slugOf(key),
        title: title.slice(key.length).trim(),
        page,
        chapter: i + 1,
        html: render(body),
        summary: body.split('\n')[0],
        related,
        sources,
      };
    });
    return {
      number: i + 1,
      title: head.split('\n')[0].replace(/^#\s+\d+\s+/, ''),
      page: lessons[0].page,
      lessons,
    };
  });
  const lessons = chapters.flatMap((c) => c.lessons);
  if (lessons.length !== pageOf.size) throw new Error(`${lang}: the PDF and the chapters differ`);
  const tasks = read(lang, 'tasks.md')
    .split('\n')
    .filter((l) => l.startsWith('- '))
    .map((line) => {
      const [label] = line.slice(2).split(' · ');
      return {
        label,
        links: [...line.matchAll(/\[(\d+\.\d+) ([^\]]+)\]/g)].map(([, key, name]) => ({
          label: name,
          href: `${home(lang)}${slugOf(key)}/`,
          page: pageOf.get(key)!,
        })),
      };
    });
  return { pages, edition, chapters, lessons, tasks };
}

export const books: Record<Lang, Book> = { cs: load('cs'), en: load('en') };
export { REPO };
