import assert from 'node:assert/strict';
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import test from 'node:test';

const base = '/agentic-software-engineering/';
const read = (path) => readFileSync(join('dist', path), 'utf8');
const ids = new Map();

/** Resolve a site address to a file and check that a named section exists there. */
function resolves(href) {
  const [path, hash] = decodeURI(href).split('#');
  const file = path.slice(base.length) + (path.endsWith('/') ? 'index.html' : '');
  if (!existsSync(join('dist', file))) return false;
  if (!hash) return true;
  if (!ids.has(file)) {
    ids.set(file, new Set([...read(file).matchAll(/\sid="([^"]+)"/g)].map((m) => m[1])));
  }
  return /^\d+$/.test(hash) ? Number(hash) <= pages : ids.get(file).has(hash);
}

const { pages, toc } = JSON.parse(readFileSync('src/data/cs.json', 'utf8'));
const lessons = toc.filter((entry) => entry.level === 2);

for (const lang of ['cs', 'en']) {
  test(`${lang}: every PDF page has a drawing and a text layer`, () => {
    assert.equal(readdirSync(join('dist', 'pages', lang)).length, pages);
    assert.equal(JSON.parse(read(`text/${lang}.json`)).length, pages);
  });

  test(`${lang}: every lesson has a page and all local links resolve`, () => {
    const files = [
      'index.html',
      ...lessons.map(({ title }) => `${title.split(' ')[0].replace('.', '-')}/index.html`),
    ];
    const broken = files.flatMap((file) =>
      [...read(join(lang, file)).matchAll(/\s(?:href|src)="([^"]+)"/g)]
        .map((m) =>
          m[1].startsWith('#') ? `${base}${lang}/${file.replace('index.html', '')}${m[1]}` : m[1],
        )
        .filter((href) => href.startsWith(base) && !resolves(href))
        .map((href) => `${file}: ${href}`),
    );
    assert.deepEqual(broken, []);
  });
}
