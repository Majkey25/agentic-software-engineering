import { recall, save } from './store';

const contents = document.querySelector<HTMLElement>('#contents')!;
const links = document.querySelectorAll<HTMLAnchorElement>('a[data-page]');
const texts = new Map([...links].map((a) => [a, a.getAttribute('href')!]));

/** Lessons open as text on small screens and in the book elsewhere, until the reader chooses. */
function apply(mode: string) {
  for (const [a, href] of texts) a.href = mode === 'text' ? href : `#${a.dataset.page}`;
  const input = contents.querySelector<HTMLInputElement>(`input[value="${mode}"]`);
  if (input) input.checked = true;
}
apply(recall('mode') ?? (matchMedia('(max-width: 700px)').matches ? 'text' : 'book'));
contents.addEventListener('change', (e) => {
  const input = e.target as HTMLInputElement;
  if (input.name !== 'mode') return;
  save('mode', input.value);
  apply(input.value);
});

// The page under the pointer appears beside the list.
const preview = contents.querySelector<HTMLElement>('.preview')!;
let shown = '';
let timer = 0;
function look(e: Event) {
  const page = (e.target as Element).closest<HTMLElement>('[data-page]')?.dataset.page;
  if (!page || page === shown || !preview.offsetParent) return;
  clearTimeout(timer);
  timer = window.setTimeout(async () => {
    shown = page;
    const img = new Image(595, 842);
    img.alt = '';
    img.src = `${preview.dataset.pages}${page}.svg`;
    await img.decode().catch(() => {});
    if (shown !== page) return;
    preview.append(img);
    const old = [...preview.children].slice(0, -1);
    const fade = img.animate(
      [
        { opacity: 0, transform: 'translateY(10px)' },
        { opacity: 1, transform: 'none' },
      ],
      { duration: 180, easing: 'cubic-bezier(0.23, 1, 0.32, 1)' },
    );
    void fade.finished.then(() => old.forEach((o) => o.remove()));
  }, 60);
}
contents.addEventListener('pointerover', look);
contents.addEventListener('focusin', look);
