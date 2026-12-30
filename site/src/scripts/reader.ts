import { Flip, PAD, type Leaf } from './flip';
import { bindChecks, recall, save } from './store';
import { fold, loadText, words, type PageText } from './text';

const RATIO = 842 / 595;
const SVG = 'http://www.w3.org/2000/svg';
const calm = matchMedia('(prefers-reduced-motion: reduce)');

const dialog = document.querySelector<HTMLDialogElement>('#reader')!;
const $ = <T extends Element = HTMLElement>(selector: string) => dialog.querySelector<T>(selector)!;
const stage = $('.stage');
const book = $('.book');
const sides = { left: $('.side.left'), right: $('.side.right') };
const slider = $<HTMLInputElement>('.scrub input');
const bubble = $<HTMLOutputElement>('.scrub output');
const count = $('.count');
const heading = $('.now');
const zoomButton = $<HTMLButtonElement>('[data-zoom]');
const cover = document.querySelector<HTMLElement>('.volume .cover');

const {
  base,
  pages: total,
  lang,
  other,
  labels,
} = JSON.parse(dialog.dataset.book!) as {
  base: string;
  pages: number;
  lang: string;
  other: string;
  labels: {
    page: string;
    spread: string;
    of: string;
    zoomIn: string;
    zoomOut: string;
    failed: string;
  };
};
/** Title and text address for every page, in order. */
const index = JSON.parse(document.querySelector('#pages')!.textContent!) as [string, string][];

let w = 0;
let h = 0;
let spread = true;
let zoomed = false;
let at = 0;
let aim = 0; // Where the last request points, even while its pages still load.
let text: PageText[] | undefined;
let query: string[] = [];
let closing = false;

// Positions. In a spread, 0 is the closed cover and n shows pages 2n and 2n + 1.
const last = () => (spread ? Math.floor(total / 2) : total - 1);
const positionOf = (page: number) => (spread ? Math.floor(page / 2) : page - 1);
const pagesAt = (i: number): [number | null, number | null] => {
  if (!spread) return [null, i + 1];
  const right = i * 2 + 1;
  return [i ? i * 2 : null, right <= total ? right : null];
};
const firstPage = (i: number) => pagesAt(i)[0] ?? pagesAt(i)[1]!;

// Pages at rest: a vector image under selectable text and links.
const elements = new Map<number, HTMLElement>();
const drawings = new Map<number, HTMLCanvasElement>();
const pageUrl = (n: number) => `${base}pages/${lang}/${n}.svg`;

function pageElement(n: number): HTMLElement {
  let el = elements.get(n);
  if (el) {
    elements.delete(n);
  } else {
    el = document.createElement('div');
    el.className = 'page';
    el.dataset.page = String(n);
    const img = new Image(595, 842);
    img.alt = '';
    img.draggable = false;
    img.src = pageUrl(n);
    img.addEventListener(
      'error',
      () => {
        el!.classList.add('failed');
        elements.delete(n); // The next visit tries again.
      },
      { once: true },
    );
    el.dataset.failed = labels.failed;
    el.append(img);
    addText(el, n);
  }
  elements.set(n, el);
  for (const [key, old] of elements) {
    if (elements.size <= 14) break;
    if (!old.isConnected) elements.delete(key);
  }
  return el;
}

function svg<K extends keyof SVGElementTagNameMap>(tag: K, attrs: Record<string, string | number>) {
  const el = document.createElementNS(SVG, tag);
  for (const [name, value] of Object.entries(attrs)) el.setAttribute(name, String(value));
  return el;
}

function addText(el: HTMLElement, n: number) {
  const page = text?.[n - 1];
  if (!page || el.querySelector('.layer')) return;
  const layer = svg('svg', { viewBox: '0 0 595 842', class: 'layer' });
  for (const [x, y, width, size, content] of page.s) {
    const run = svg('text', {
      x,
      y,
      'font-size': size,
      textLength: width,
      lengthAdjust: 'spacingAndGlyphs',
    });
    run.textContent = content;
    layer.append(run);
  }
  for (const [x0, y0, x1, y1, target] of page.a) {
    const a = svg('a', { href: typeof target === 'number' ? `#${target}` : target });
    const label = page.s.find(([x, y]) => x >= x0 - 1 && x <= x1 && y >= y0 && y <= y1 + 1)?.[4];
    if (label) a.setAttribute('aria-label', label);
    a.append(svg('rect', { x: x0, y: y0, width: x1 - x0, height: y1 - y0, rx: 2 }));
    layer.append(a);
  }
  el.append(layer);
  for (const [x0, y0, x1, y1, key, label] of page.c ?? []) {
    const box = document.createElement('input');
    box.type = 'checkbox';
    box.dataset.check = key;
    box.ariaLabel = label;
    box.style.cssText = `left:${(x0 / 595) * 100}%;top:${(y0 / 842) * 100}%;width:${((x1 - x0) / 595) * 100}%;height:${((y1 - y0) / 842) * 100}%`;
    el.append(box);
  }
  bindChecks(el);
  mark(el);
}

/** Outline every search word on the page. */
function mark(el: HTMLElement) {
  const layer = el.querySelector('.layer');
  if (!layer) return;
  layer.querySelectorAll('.hit').forEach((hit) => hit.remove());
  if (!query.length || !el.isConnected) return;
  for (const run of layer.querySelectorAll('text')) {
    const content = fold(run.textContent ?? '');
    const size = Number(run.getAttribute('font-size'));
    const y = Number(run.getAttribute('y'));
    for (const word of query) {
      for (let i = content.indexOf(word); i >= 0; i = content.indexOf(word, i + word.length)) {
        const from = run.getStartPositionOfChar(i).x;
        const to = run.getEndPositionOfChar(i + word.length - 1).x;
        layer.prepend(
          svg('rect', {
            class: 'hit',
            x: from - 1,
            y: y - size * 0.9,
            width: to - from + 2,
            height: size * 1.2,
            rx: 2,
          }),
        );
      }
    }
  }
}

function show(side: 'left' | 'right', page: number | null) {
  const host = sides[side];
  if (page === null) host.replaceChildren();
  else if (host.firstElementChild !== elements.get(page) || !elements.has(page)) {
    const el = pageElement(page);
    host.replaceChildren(el);
    mark(el);
  }
}

// Drawings of pages for the moving sheet, with the same shading at the spine as the page at rest.
async function drawing(n: number) {
  if (drawings.has(n) || n < 1 || n > total) return;
  const img = pageElement(n).querySelector('img')!;
  const width = w;
  try {
    await img.decode();
  } catch {
    return;
  }
  if (width !== w || drawings.has(n)) return;
  const dpr = Math.min(devicePixelRatio, 2);
  const canvas = document.createElement('canvas');
  canvas.width = Math.round(w * dpr);
  canvas.height = Math.round(h * dpr);
  const ctx = canvas.getContext('2d')!;
  ctx.fillStyle = '#fff';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
  if (spread) {
    const right = n % 2 === 1;
    const reach = canvas.width * 0.08;
    const shade = ctx.createLinearGradient(
      right ? 0 : canvas.width,
      0,
      right ? reach : canvas.width - reach,
      0,
    );
    shade.addColorStop(0, 'rgb(12 34 52 / 0.15)');
    shade.addColorStop(1, 'rgb(12 34 52 / 0)');
    ctx.fillStyle = shade;
    ctx.fillRect(0, 0, canvas.width, canvas.height);
  }
  drawings.set(n, canvas);
  for (const key of drawings.keys()) {
    if (drawings.size <= 10) break;
    const near = (i: number) => Math.abs(positionOf(key) - i) < 2;
    if (!near(at) && !near(aim)) drawings.delete(key);
  }
}

function prefetch() {
  const near = [at, at + 1, at - 1].filter((i) => i >= 0 && i <= last()).flatMap(pagesAt);
  if (calm.matches) near.forEach((n) => n && pageElement(n));
  else near.forEach((n) => n && void drawing(n));
}

// Turning. Progress runs from 0 (sheet on the right) to 1 (sheet on the left).
interface Turn {
  to: number;
  dir: 1 | -1;
  leaves: Leaf[];
  p: number;
  v: number;
  goal: number;
  speed: number;
  held: boolean;
}
const flip = new Flip($<HTMLCanvasElement>('.sheet'), (n) => drawings.get(n));
let turn: Turn | undefined;
let frame = 0;
let ticket = 0;

function begin(to: number, dir: 1 | -1, speed = 9): Turn {
  const [fromLeft, fromRight] = pagesAt(at);
  const [toLeft, toRight] = pagesAt(to);
  const leaves: Leaf[] = Array.from({ length: Math.min(4, Math.abs(to - at)) }, () => ({
    front: null,
    back: null,
  }));
  if (dir > 0) {
    leaves[0].front = fromRight;
    leaves.at(-1)!.back = spread ? toLeft : null;
    show('right', toRight);
  } else {
    leaves.at(-1)!.back = spread ? fromLeft : null;
    leaves[0].front = toRight;
    if (spread) show('left', toLeft);
  }
  const start = dir > 0 ? 0 : 1;
  turn = { to, dir, leaves, p: start, v: 0, goal: start, speed, held: false };
  book.classList.add('turning');
  paint();
  return turn;
}

function paint() {
  if (!turn) return;
  flip.draw(turn.leaves, turn.p);
  if (spread && (at === 0 || turn.to === 0)) shift(1 - turn.p);
}

/** The closed book sits in the middle and slides aside as it opens. */
const shift = (closed: number) => {
  book.style.transform = closed ? `translateX(${(-w / 2) * closed}px)` : '';
};

let before = 0;
function run() {
  cancelAnimationFrame(frame);
  before = performance.now();
  frame = requestAnimationFrame(tick);
}

function tick(now: number) {
  if (!turn || turn.held) return;
  const dt = Math.min(0.034, (now - before) / 1000);
  before = now;
  // A critically damped spring keeps the speed of the hand and never bounces.
  for (let i = 0; i < 4; i++) {
    turn.v += (turn.speed ** 2 * (turn.goal - turn.p) - 2 * turn.speed * turn.v) * (dt / 4);
    turn.p += turn.v * (dt / 4);
  }
  turn.p = Math.min(1, Math.max(0, turn.p));
  const near = Math.abs(turn.goal - turn.p) < 0.004 && Math.abs(turn.v) < 0.08;
  if (near && (turn.goal === 0 || turn.goal === 1)) return settle();
  paint();
  if (!near) frame = requestAnimationFrame(tick);
}

/** Finish the current turn at once. */
function settle() {
  cancelAnimationFrame(frame);
  if (!turn) return;
  const done = turn.dir > 0 ? turn.goal === 1 : turn.goal === 0;
  if (done) at = turn.to;
  turn = undefined;
  rest();
}

function rest() {
  aim = at;
  const [left, right] = pagesAt(at);
  show('left', left);
  show('right', right);
  book.classList.remove('turning');
  shift(spread && at === 0 ? 1 : 0);
  flip.clear();
  prefetch();
}

/** Update every label and address for the page being opened. */
function announce(i: number) {
  const page = firstPage(i);
  const [title, address] = index[page - 1];
  const [a, b] = pagesAt(i);
  count.textContent = `${a && b ? `${labels.spread} ${a}–${b}` : `${labels.page} ${page}`} ${labels.of} ${total}`;
  heading.textContent = title;
  slider.value = String(page);
  slider.setAttribute('aria-valuetext', `${labels.page} ${page}, ${title}`);
  slider.parentElement!.style.setProperty('--done', String((page - 1) / (total - 1)));
  book.style.setProperty('--read', String(i / last()));
  $<HTMLAnchorElement>('[data-text]').href = address;
  $<HTMLAnchorElement>('[data-other]').href = `${base}${other}/#${page}`;
  for (const [name, off] of [
    ['back', i === 0],
    ['on', i === last()],
  ] as const) {
    const button = $<HTMLButtonElement>(`.turn.${name}`);
    // A disabled button loses focus, and the arrow keys with it.
    if (off && button === document.activeElement) stage.focus();
    button.disabled = off;
  }
  document.querySelector('[data-lang-link]')?.setAttribute('href', `${base}${other}/`);
  history.replaceState(history.state, '', `#${page}`);
  if (page > 1) save('page', String(page));
}

/** Drop a request whose pages are still loading. */
function forget() {
  if (aim === at) return;
  ticket++;
  aim = at;
  announce(at);
}

type How = 'turn' | 'key' | 'jump';

async function go(i: number, how: How = 'turn') {
  i = Math.min(last(), Math.max(0, i));
  const busy = turn && !isPeek();
  if (turn) {
    turn.goal = busy ? (turn.dir > 0 ? 1 : 0) : turn.dir > 0 ? 0 : 1;
    settle();
  }
  if (i === at) return forget();
  aim = i;
  announce(i);
  if (how === 'jump' || calm.matches || zoomed || (how === 'key' && busy)) {
    at = i;
    ticket++;
    rest();
    stage.scrollTop = 0;
    return;
  }
  const mine = ++ticket;
  const dir = i > at ? 1 : -1;
  const needed = [...pagesAt(at), ...pagesAt(i)].filter((n) => n !== null);
  // Wait briefly for pages that are still downloading. A blank sheet stands in after that.
  await Promise.race([Promise.all(needed.map(drawing)), new Promise((r) => setTimeout(r, 500))]);
  if (mine !== ticket || turn) return;
  const started = begin(i, dir, how === 'key' ? 20 : 9);
  started.goal = dir > 0 ? 1 : 0;
  run();
}

// Lifting a corner on hover shows where to grab.
const PEEK = 0.07;
const isPeek = () => !!turn && !turn.held && turn.goal !== (turn.dir > 0 ? 1 : 0);

function peek(dir: 1 | -1) {
  if (turn || aim !== at || calm.matches || zoomed) return;
  const to = at + dir;
  if (to < 0 || to > last()) return;
  begin(to, dir).goal = dir > 0 ? PEEK : 1 - PEEK;
  run();
}

function unpeek() {
  if (!turn || !isPeek()) return;
  turn.goal = turn.dir > 0 ? 0 : 1;
  run();
}

// Dragging with a mouse from the outer edge, or with a finger anywhere on the page.
let grab: { id: number; x: number; y: number; dir?: 1 | -1; t: number } | undefined;
let dragged = false;

function onDown(e: PointerEvent) {
  if (zoomed || calm.matches || grab || !e.isPrimary || (visualViewport?.scale ?? 1) > 1.05) return;
  const edge = (e.target as Element).closest<HTMLElement>('.edge');
  if (e.pointerType === 'mouse' && (!edge || e.button)) return;
  dragged = false;
  grab = { id: e.pointerId, x: e.clientX, y: e.clientY, t: e.timeStamp };
}

function onMove(e: PointerEvent) {
  if (!grab || e.pointerId !== grab.id) return;
  if (!e.buttons) return void (grab = undefined);
  const dx = e.clientX - grab.x;
  if (!grab.dir) {
    if (Math.abs(dx) < 8 || Math.abs(dx) < Math.abs(e.clientY - grab.y) * 1.2) return;
    const dir = dx < 0 ? 1 : -1;
    if (turn && !isPeek()) settle();
    if (turn && turn.dir !== dir) {
      turn.goal = turn.dir > 0 ? 0 : 1;
      settle();
    }
    const to = at + dir;
    if (to < 0 || to > last()) return void (grab = undefined);
    if (!turn) forget();
    if (!turn) begin(to, dir);
    turn!.held = true;
    dragged = true;
    grab.dir = dir;
    stage.setPointerCapture(e.pointerId);
    book.classList.add('held');
    return;
  }
  // The free edge follows the pointer. A finger starts anywhere, so count from the edge it moves.
  const start = grab.dir > 0 ? w : -w;
  const p = flip.progressAt(
    start + (e.clientX - grab.x) * (e.pointerType === 'mouse' || !spread ? 1 : 1.4),
  );
  const dt = Math.max(1, e.timeStamp - grab.t) / 1000;
  turn!.v = turn!.v * 0.6 + ((p - turn!.p) / dt) * 0.4;
  turn!.p = p;
  grab.t = e.timeStamp;
  paint();
}

function onUp(e: PointerEvent) {
  if (!grab || e.pointerId !== grab.id) return;
  const { dir, t } = grab;
  grab = undefined;
  book.classList.remove('held');
  if (!dir || !turn) return;
  if (e.timeStamp - t > 80) turn.v = 0;
  const landing = turn.p + turn.v * 0.18;
  const travelled = turn.dir > 0 ? landing : 1 - landing;
  const done = e.type !== 'pointercancel' && travelled > 0.28;
  turn.goal = done === turn.dir > 0 ? 1 : 0;
  turn.v = Math.max(-6, Math.min(6, turn.v));
  turn.held = false;
  if (done) {
    aim = turn.to;
    announce(aim);
  }
  run();
}

// Size.
function layout() {
  const box = stage.getBoundingClientRect();
  if (!box.width) return;
  // A resize ends a drag, and a turn in progress lands before pages are counted again.
  grab = undefined;
  book.classList.remove('held');
  if (turn) settle();
  const page = firstPage(aim);
  const wide = box.width >= 820 && box.width / box.height > 1.12;
  const roomX = box.width - (wide ? 150 : box.width > 600 ? 144 : 0);
  const roomY = box.height - (box.width > 600 ? 28 : 0);
  spread = wide;
  h = Math.min(roomY, (roomX / (wide ? 2 : 1)) * RATIO);
  if (zoomed) h *= wide ? 1.7 : 2;
  w = Math.round(h / RATIO);
  h = Math.round(w * RATIO);
  drawings.clear();
  ticket++;
  at = Math.min(last(), positionOf(page));
  book.style.setProperty('--w', `${w}px`);
  book.style.setProperty('--h', `${h}px`);
  dialog.classList.toggle('spread', spread);
  dialog.classList.toggle('zoomed', zoomed);
  if (!zoomed) flip.resize(w, h, Math.min(devicePixelRatio, 2));
  flip.canvas.style.left = `${spread ? w : 0}px`;
  flip.canvas.style.marginLeft = `${-w * (1 + PAD)}px`;
  flip.canvas.style.top = `${-h * PAD}px`;
  announce(at);
  rest();
}

function zoom(on: boolean) {
  zoomed = on;
  zoomButton.ariaLabel = zoomButton.title = on ? labels.zoomOut : labels.zoomIn;
  zoomButton.ariaPressed = String(on);
  layout();
  if (on)
    stage.scrollTo({ left: spread ? (stage.scrollWidth - stage.clientWidth) / 2 : 0, top: 0 });
}

// Opening and closing. The address holds the page, so Back closes the book.
async function open(page: number, from: 'cover' | 'link') {
  if (dialog.open) return void go(positionOf(page));
  const reveal = () => {
    cover?.style.removeProperty('view-transition-name');
    at = aim = 0;
    dialog.showModal();
    layout();
    if (from === 'link') {
      at = positionOf(page);
      announce(at);
      rest();
    }
  };
  void loadText(`${base}text/${lang}.json`).then(
    (loaded) => {
      text = loaded;
      for (const [n, el] of elements) addText(el, n);
    },
    () => {},
  );
  if (from === 'link' || calm.matches || !document.startViewTransition || !cover) {
    reveal();
    if (from === 'cover') void go(positionOf(page), 'jump');
    return;
  }
  cover.style.setProperty('view-transition-name', 'book');
  const transition = document.startViewTransition(() => {
    reveal();
    sides.right.style.setProperty('view-transition-name', 'book');
  });
  await transition.finished.catch(() => {});
  sides.right.style.removeProperty('view-transition-name');
  if (!dialog.open) return;
  void go(Math.max(1, positionOf(page)));
}

function close() {
  if (closing) return;
  if (history.state?.book) {
    closing = true;
    history.back();
  } else {
    history.replaceState(null, '', location.pathname + location.search);
    sync();
  }
}

function sync() {
  closing = false;
  const page = Number(/^#(\d+)$/.exec(location.hash)?.[1]);
  if (page >= 1 && page <= total) {
    if (!dialog.open) void open(page, 'link');
    else if (positionOf(page) !== aim) void go(positionOf(page));
  } else if (dialog.open) {
    if (zoomed) zoom(false);
    if (turn) settle();
    dialog.close();
    resume();
  }
}

function resume() {
  const page = Number(recall('page'));
  if (!(page > 1 && page <= total)) return;
  for (const opener of document.querySelectorAll<HTMLElement>('[data-open]')) {
    opener.dataset.open = String(page);
    if (opener.dataset.resume) opener.textContent = `${opener.dataset.resume} ${page}`;
  }
}

function push(page: number) {
  history.pushState({ book: true }, '', `#${page}`);
}

document.addEventListener('click', (e) => {
  const target = e.target as Element;
  const opener = target.closest<HTMLElement>('[data-open]');
  if (opener) {
    const page = Number(opener.dataset.open);
    push(page);
    void open(page, 'cover');
    return;
  }
  const link = target.closest<HTMLAnchorElement | SVGAElement>('a[href*="#"]');
  const href = link?.getAttribute('href') ?? '';
  const page = Number(/#(\d+)$/.exec(href)?.[1]);
  if (!page || e.ctrlKey || e.metaKey || e.shiftKey) return;
  const path = new URL(href, location.href).pathname;
  if (path !== location.pathname) return;
  e.preventDefault();
  if (dialog.open) void go(positionOf(page));
  else {
    push(page);
    void open(page, 'link');
  }
});

/** The search dialog hands over its words so that the page can show them. */
document.addEventListener('ase:search', (e) => {
  query = words((e as CustomEvent<string>).detail);
  for (const el of elements.values()) mark(el);
});

$('[data-close]').addEventListener('click', close);
dialog.addEventListener('cancel', (e) => {
  e.preventDefault();
  close();
});
dialog.addEventListener('close', () => /^#\d+$/.test(location.hash) && close());
$('.turn.back').addEventListener('click', () => void go(aim - 1));
$('.turn.on').addEventListener('click', () => void go(aim + 1));
zoomButton.addEventListener('click', () => zoom(!zoomed));

for (const edge of dialog.querySelectorAll<HTMLElement>('.edge')) {
  const dir = edge.classList.contains('on') ? 1 : -1;
  edge.addEventListener('mousedown', (e) => e.preventDefault());
  edge.addEventListener('pointerenter', (e) => e.pointerType === 'mouse' && peek(dir));
  edge.addEventListener('pointerleave', () => !grab?.dir && unpeek());
  edge.addEventListener('click', () => {
    if (dragged || (turn && !isPeek())) return;
    const to = at + dir;
    if (to < 0 || to > last()) return;
    if (!turn) return void go(to);
    turn.goal = dir > 0 ? 1 : 0;
    aim = to;
    announce(to);
    run();
  });
}
stage.addEventListener('pointerdown', onDown);
stage.addEventListener('pointermove', onMove);
stage.addEventListener('pointerup', onUp);
stage.addEventListener('pointercancel', onUp);

slider.addEventListener('input', () => {
  const page = Number(slider.value);
  bubble.textContent = `${page}  ${index[page - 1][0]}`;
  slider.parentElement!.style.setProperty('--done', String((page - 1) / (total - 1)));
  slider.parentElement!.classList.add('moving');
});
slider.addEventListener('change', () => {
  slider.parentElement!.classList.remove('moving');
  void go(positionOf(Number(slider.value)));
});

dialog.addEventListener('keydown', (e) => {
  if (e.ctrlKey || e.metaKey || e.altKey || e.target === slider) return;
  const moves: Record<string, number> = {
    ArrowRight: aim + 1,
    PageDown: aim + 1,
    ArrowLeft: aim - 1,
    PageUp: aim - 1,
    Home: 0,
    End: last(),
  };
  if (e.key in moves) {
    if (zoomed && e.key.startsWith('Page')) return;
    e.preventDefault();
    void go(moves[e.key], 'key');
  } else if (e.key === '+' || e.key === '-') zoom(e.key === '+');
});

let resizing = 0;
new ResizeObserver(() => {
  cancelAnimationFrame(resizing);
  resizing = requestAnimationFrame(() => dialog.open && layout());
}).observe(stage);
addEventListener('popstate', sync);
addEventListener('hashchange', sync);

resume();
sync();
