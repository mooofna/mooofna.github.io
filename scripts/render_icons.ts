// Renders PNG versions of public/favicon.svg for browsers and devices that do not use SVG icons.
//   node scripts/render_icons.ts   writes public/favicon-32.png, public/apple-touch-icon.png
//                                  and public/icon-512.png, which scripts/make_ico.py packs into favicon.ico
import { readFileSync } from 'node:fs';
import { chromium } from '@playwright/test';

const svg = readFileSync('public/favicon.svg', 'utf8');
const pathMatch = svg.match(/<path d="([^"]+)"\/>/);
if (!pathMatch) throw new Error('Could not find glyph path in public/favicon.svg');
const glyphPath = pathMatch[1];

// Fallback raster icons use a crisp warm-paper editorial tile so they stay legible on any chrome.
function tiledSvg(rounded: boolean): string {
  const rx = rounded ? ' rx="14"' : '';
  const border = rounded
    ? '<rect x="1" y="1" width="62" height="62" rx="14" fill="#f7f7f5" stroke="#282828" stroke-opacity="0.14" stroke-width="2"/>'
    : `<rect width="64" height="64"${rx} fill="#f7f7f5"/>`;
  return (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">' +
    border +
    `<g transform="translate(32 32) scale(0.76) translate(-32 -32)">` +
    `<path fill="#1e1e1e" d="${glyphPath}"/></g></svg>`
  );
}

const browser = await chromium.launch();
async function render(source: string, size: number, out: string) {
  const page = await browser.newPage({ viewport: { width: size, height: size } });
  const src = `data:image/svg+xml;base64,${Buffer.from(source).toString('base64')}`;
  await page.setContent(
    `<html><body style="margin:0;background:transparent"><img src="${src}" width="${size}" height="${size}" style="display:block"></body></html>`
  );
  await page.screenshot({ path: out, omitBackground: true });
  await page.close();
  console.log(`wrote ${out}`);
}
await render(tiledSvg(true), 32, 'public/favicon-32.png');
await render(tiledSvg(false), 180, 'public/apple-touch-icon.png');
await render(tiledSvg(true), 512, 'public/icon-512.png');
await browser.close();
