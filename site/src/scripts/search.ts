import { bodyText, fold, loadText, words } from './text';
import { recall } from './store';

const dialog = document.querySelector<HTMLDialogElement>('#search')!;
const input = dialog.querySelector('input')!;
const list = dialog.querySelector('ol')!;
const status = dialog.querySelector('p')!;
const { text, home, hint, loading, none, failed } = dialog.dataset as Record<string, string>;
/** Title and text address for every page, in order. */
const index = JSON.parse(document.querySelector('#pages')!.textContent!) as [string, string][];

let pages: { body: string; folded: string; title: string }[] | undefined;

async function load() {
  if (pages) return;
  status.textContent = loading;
  try {
    pages = (await loadText(text)).map((page, i) => {
      const body = bodyText(page);
      return { body, folded: fold(body), title: fold(index[i][0]) };
    });
    find();
  } catch {
    status.textContent = failed;
  }
}

function find() {
  const terms = words(input.value);
  list.replaceChildren();
  if (!pages) return;
  if (!terms.length) {
    status.textContent = hint;
    return;
  }
  const hits = pages
    .map((page, i) => ({ page, i }))
    .filter(({ page }) => terms.every((t) => page.folded.includes(t)))
    // Pages 2 and 3 only list other pages.
    .filter(({ i }) => i !== 1 && i !== 2)
    .map((hit) => ({ ...hit, inTitle: terms.every((t) => hit.page.title.includes(t)) }))
    .sort((a, b) => Number(b.inTitle) - Number(a.inTitle) || a.i - b.i);
  status.textContent = hits.length ? '' : none;
  const asText = recall('mode') === 'text' && !document.querySelector('#reader[open]');
  for (const { page, i } of hits.slice(0, 40)) {
    const item = document.createElement('li');
    const link = document.createElement('a');
    const [title, address] = index[i];
    link.href = asText ? address : `${home}#${i + 1}`;
    const name = document.createElement('strong');
    name.textContent = title;
    const number = document.createElement('span');
    number.textContent = String(i + 1);
    const excerpt = document.createElement('small');
    excerpt.append(...snippet(page.body, page.folded, terms));
    link.append(name, number, excerpt);
    item.append(link);
    list.append(item);
  }
}

function snippet(body: string, folded: string, terms: string[]): (string | HTMLElement)[] {
  const first = Math.min(...terms.map((t) => folded.indexOf(t)));
  const from = first < 50 ? 0 : body.indexOf(' ', first - 50) + 1;
  const to = Math.min(body.length, from + 170);
  const parts: (string | HTMLElement)[] = [from ? '… ' : ''];
  let i = from;
  while (i < to) {
    const next = terms
      .map((t) => ({ t, k: folded.indexOf(t, i) }))
      .filter(({ k }) => k >= 0 && k < to)
      .sort((a, b) => a.k - b.k)[0];
    if (!next) break;
    const mark = document.createElement('mark');
    mark.textContent = body.slice(next.k, next.k + next.t.length);
    parts.push(body.slice(i, next.k), mark);
    i = next.k + next.t.length;
  }
  parts.push(body.slice(i, to), to < body.length ? ' …' : '');
  return parts;
}

function open() {
  if (dialog.open) return;
  dialog.showModal();
  input.select();
  void load();
}

document.addEventListener('click', (e) => {
  if ((e.target as Element).closest('[data-search]')) open();
});
document.addEventListener('keydown', (e) => {
  const typing = (e.target as Element).matches(
    'input:not([type=checkbox], [type=range]), textarea',
  );
  if ((e.key === '/' && !typing) || (e.key === 'k' && (e.ctrlKey || e.metaKey))) {
    e.preventDefault();
    open();
  }
});
input.addEventListener('input', find);
dialog.querySelector('.plain')!.addEventListener('click', () => dialog.close());
dialog.querySelector('form')!.addEventListener('submit', (e) => {
  e.preventDefault();
  list.querySelector('a')?.click();
});
list.addEventListener('click', (e) => {
  if (!(e.target as Element).closest('a')) return;
  document.dispatchEvent(new CustomEvent('ase:search', { detail: input.value }));
  dialog.close();
});
// Safari does not close a dialog on an outside click by itself.
if (!('closedBy' in HTMLDialogElement.prototype)) {
  dialog.addEventListener('click', (e) => e.target === dialog && dialog.close());
}
