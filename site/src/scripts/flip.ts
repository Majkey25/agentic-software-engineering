/** Draws bending sheets of paper around a spine. Used only while a page is moving. */
export interface Leaf {
  front: number | null;
  back: number | null;
}

const SLICES = 56;
const LEAD = 0.42; // How far the free edge runs ahead of the spine.
const STAGGER = 0.16; // Delay between sheets when several turn together.
const CAMERA = 5; // Distance of the eye in page widths.
export const PAD = 0.16; // Room above and below for sheets that rise towards the eye.

const clamp = (v: number) => Math.min(1, Math.max(0, v));

interface Slice {
  x0: number;
  x1: number;
  z0: number;
  z1: number;
  u: number;
  sin: number;
  leaf: Leaf;
  order: number;
}

export class Flip {
  private ctx: CanvasRenderingContext2D;
  private w = 0;
  private h = 0;

  constructor(
    readonly canvas: HTMLCanvasElement,
    private art: (page: number) => CanvasImageSource | undefined,
  ) {
    this.ctx = canvas.getContext('2d')!;
  }

  /** The canvas spans both sides of the spine plus padding. */
  resize(w: number, h: number, dpr: number) {
    this.w = w;
    this.h = h;
    const width = w * 2 * (1 + PAD);
    const height = h * (1 + 2 * PAD);
    this.canvas.width = Math.round(width * dpr);
    this.canvas.height = Math.round(height * dpr);
    this.canvas.style.width = `${width}px`;
    this.canvas.style.height = `${height}px`;
    this.ctx.setTransform(dpr, 0, 0, dpr, (width / 2) * dpr, (height / 2) * dpr);
  }

  /** Where the free edge of a single sheet appears, measured from the spine. */
  private edge(progress: number) {
    let x = 0;
    let z = 0;
    for (let j = 0; j < SLICES; j++) {
      const angle = Math.PI * clamp(progress * (1 + LEAD) - LEAD * (1 - j / SLICES));
      x += (Math.cos(angle) * this.w) / SLICES;
      z += (Math.sin(angle) * this.w) / SLICES;
    }
    return x * (CAMERA / (CAMERA - z / this.w));
  }

  /** The progress that puts the free edge under the pointer. */
  progressAt(x: number) {
    let low = 0;
    let high = 1;
    for (let i = 0; i < 16; i++) {
      const middle = (low + high) / 2;
      if (this.edge(middle) > x) low = middle;
      else high = middle;
    }
    return (low + high) / 2;
  }

  clear() {
    const { ctx, w, h } = this;
    ctx.clearRect(-w * 2, -h, w * 4, h * 2);
  }

  /** At 0 every sheet lies on the right, at 1 on the left. */
  draw(leaves: Leaf[], progress: number) {
    const { ctx, w, h } = this;
    this.clear();
    const slices: Slice[] = [];
    const count = leaves.length;
    leaves.forEach((leaf, i) => {
      const p = clamp(progress * (1 + STAGGER * (count - 1)) - STAGGER * i);
      const order = p < 0.5 ? count - i : i;
      let x = 0;
      let z = 0;
      let lift = 0;
      for (let j = 0; j < SLICES; j++) {
        const u = j / SLICES;
        const angle = Math.PI * clamp(p * (1 + LEAD) - LEAD * (1 - u));
        const nx = x + (Math.cos(angle) * w) / SLICES;
        const nz = z + (Math.sin(angle) * w) / SLICES;
        slices.push({ x0: x, x1: nx, z0: z, z1: nz, u, sin: Math.sin(angle), leaf, order });
        x = nx;
        z = nz;
        lift = Math.max(lift, z);
      }
      this.shadow(x, lift / w);
    });
    slices.sort((a, b) => a.z0 + a.order * 0.4 - (b.z0 + b.order * 0.4));
    const eye = w * CAMERA;
    for (const s of slices) {
      const left = s.x0 * (eye / (eye - s.z0));
      const right = s.x1 * (eye / (eye - s.z1));
      const scale = eye / (eye - (s.z0 + s.z1) / 2);
      const facing = right >= left;
      const x = Math.min(left, right);
      const width = Math.abs(right - left) + 0.7;
      const height = h * scale;
      const page = facing ? s.leaf.front : s.leaf.back;
      const art = page ? this.art(page) : undefined;
      if (art instanceof HTMLCanvasElement) {
        const from = facing ? s.u : 1 - s.u - 1 / SLICES;
        const cut = art.width / SLICES;
        ctx.drawImage(art, from * art.width, 0, cut, art.height, x, -height / 2, width, height);
      } else {
        ctx.fillStyle = '#fff';
        ctx.fillRect(x, -height / 2, width, height);
      }
      const shade = s.sin * (facing ? 0.3 : 0.16);
      if (shade > 0.004) {
        ctx.fillStyle = `rgb(12 34 52 / ${shade})`;
        ctx.fillRect(x, -height / 2, width, height);
      }
    }
  }

  /** A soft shadow that the raised edge casts on the page beneath. */
  private shadow(edge: number, lift: number) {
    if (lift < 0.01) return;
    const { ctx, w, h } = this;
    const reach = w * 0.3 * Math.sign(edge || 1);
    const gradient = ctx.createLinearGradient(edge, 0, edge + reach, 0);
    gradient.addColorStop(0, `rgb(12 34 52 / ${0.3 * Math.min(1, lift * 1.6)})`);
    gradient.addColorStop(1, 'rgb(12 34 52 / 0)');
    ctx.save();
    ctx.beginPath();
    ctx.rect(edge < 0 ? -w : 0, -h / 2, w, h);
    ctx.clip();
    ctx.fillStyle = gradient;
    ctx.fillRect(Math.min(edge, edge + reach), -h / 2, Math.abs(reach), h);
    ctx.restore();
  }
}
