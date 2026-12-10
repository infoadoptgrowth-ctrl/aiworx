#!/usr/bin/env node
/* Writes sitemap.xml from the HTML pages in the repo.
   Every page with a self-referencing canonical and no noindex is listed; lastmod is the date of the
   page's last git commit (or today for a page with uncommitted changes).
   Run it after adding, removing or editing pages:  npm run sitemap */
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { join, relative } from 'node:path';

const ROOT = join(import.meta.dirname, '..');
const ORIGIN = 'https://aiworxllc.com';
const SKIP_DIRS = new Set(['node_modules', 'assets', 'api', 'scripts', '.git', '.vercel']);

function pages(dir) {
  const out = [];
  for (const ent of readdirSync(dir, { withFileTypes: true })) {
    if (ent.isDirectory()) {
      if (!SKIP_DIRS.has(ent.name) && !ent.name.startsWith('.')) out.push(...pages(join(dir, ent.name)));
    } else if (ent.name.endsWith('.html')) out.push(join(dir, ent.name));
  }
  return out;
}

const today = new Date().toISOString().slice(0, 10);
function lastmod(file) {
  const rel = relative(ROOT, file);
  try {
    const dirty = execFileSync('git', ['status', '--porcelain', '--', rel], { cwd: ROOT, encoding: 'utf8' }).trim();
    if (dirty) return today;
    const d = execFileSync('git', ['log', '-1', '--format=%cs', '--', rel], { cwd: ROOT, encoding: 'utf8' }).trim();
    return d || today;
  } catch {
    return today;
  }
}

/* rough priority from the page type; search engines treat it as a hint at most */
function priority(path) {
  if (path === '/') return '1.0';
  if (path === '/services') return '0.9';
  if (/^\/(service-|contact|pricing|work$)/.test(path)) return '0.8';
  if (/^\/(about|blog$)/.test(path)) return '0.7';
  if (/^\/(blog-|work)/.test(path)) return '0.6';
  if (/^\/(cookies|privacy|terms)/.test(path)) return '0.3';
  return '0.5';
}

const entries = [];
for (const file of pages(ROOT)) {
  const html = readFileSync(file, 'utf8');
  const head = html.slice(0, html.indexOf('</head>'));
  if (/<meta[^>]+name="robots"[^>]+noindex/i.test(head)) continue;
  const canon = head.match(/<link[^>]+rel="canonical"[^>]+href="([^"]+)"/i)?.[1];
  if (!canon || !canon.startsWith(ORIGIN)) continue;
  const rel = '/' + relative(ROOT, file).replace(/\\/g, '/').replace(/(^|\/)index\.html$/, '').replace(/\.html$/, '');
  const path = rel === '/' ? '/' : rel.replace(/\/$/, '');
  if (canon !== ORIGIN + path && canon !== ORIGIN + path + '/') continue; // canonicalised elsewhere
  entries.push({ loc: canon, lastmod: lastmod(file), priority: priority(path) });
}
entries.sort((a, b) => b.priority - a.priority || a.loc.localeCompare(b.loc));

const xml =
  '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  entries.map((e) => `  <url><loc>${e.loc}</loc><lastmod>${e.lastmod}</lastmod><priority>${e.priority}</priority></url>`).join('\n') +
  '\n</urlset>\n';
writeFileSync(join(ROOT, 'sitemap.xml'), xml);
console.log(`sitemap.xml: ${entries.length} URLs`);
