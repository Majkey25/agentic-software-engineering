/** x, baseline, width, size and text of one run on a page. */
export type Span = [number, number, number, number, string];
export interface PageText {
  s: Span[];
  a: [number, number, number, number, number | string][];
  c?: [number, number, number, number, string, string][];
}

const loads = new Map<string, Promise<PageText[]>>();

/** Fetch the text layer once. A failed download can be retried. */
export function loadText(url: string): Promise<PageText[]> {
  let load = loads.get(url);
  if (!load) {
    load = fetch(url).then((r) => {
      if (!r.ok) throw new Error(`${r.status} ${url}`);
      return r.json();
    });
    load.catch(() => loads.delete(url));
    loads.set(url, load);
  }
  return load;
}

/** Lowercase and drop accents while keeping one character per character. */
export const fold = (text: string) =>
  Array.from(text, (c) => {
    const plain = c.normalize('NFD')[0].toLowerCase();
    return plain.length === c.length ? plain : c;
  }).join('');

export const words = (query: string) =>
  fold(query)
    .split(/\s+/)
    .filter((w) => w.length > 1);

/** Text between the running header and the footer. */
export const bodyText = (page: PageText) =>
  page.s
    .filter(([, y]) => y > 60 && y < 795)
    .map((s) => s[4])
    .join(' ');
