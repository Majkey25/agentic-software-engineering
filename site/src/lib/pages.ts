import { home, type Book } from './book';
import { strings, type Lang } from './i18n';

/** Title and text address for every page of the PDF. */
export function pageIndex(lang: Lang, book: Book): [string, string][] {
  const t = strings[lang];
  const start = home(lang);
  const pages: [string, string][] = Array.from({ length: book.pages }, () => [t.title, start]);
  pages[1] = [t.contents, `${start}#contents`];
  pages[2] = [t.tasks, `${start}#tasks`];
  for (let i = 3; i < book.pages; i++) {
    const lesson = book.lessons.findLast((l) => l.page <= i + 1)!;
    pages[i] = [`${lesson.key} ${lesson.title}`, `${start}${lesson.slug}/`];
  }
  pages[book.pages - 1] = [
    lang === 'cs' ? 'O zdrojích a příkladech' : 'Sources and examples',
    `${start}#about`,
  ];
  return pages;
}
