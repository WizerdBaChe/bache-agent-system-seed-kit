#!/usr/bin/env node
// Regeneration source for docs/assets/flow.<lang>.svg: the README "install flow" picture.
// Reader picture (audience-fit A1): every node depicts one step of seed/SETUP-AND-UPGRADE.md Part B
// (numbered badge = the step number there), plus the three exits that Part B defines. Hand-placed
// on a grid; the model asserts rule on geometry (diagonals, endpoints, terminal runs, edges through
// nodes, crossings, parallel runs, spacing) and the layout is built with zero crossings.
//
//   node docs/assets/flow.build.mjs [--lang en]   build the SVG + model asserts (exit 1 on any FAIL)
//   node docs/assets/flow.build.mjs --selftest    known-bad controls must FAIL (exit 2 if not)
//   node docs/assets/flow.build.mjs --mapping     print the node/edge -> source table
//
// The PNG and the in-browser text-fit check come from build_assets.py. Needs only Node.js (stdlib).

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const li = process.argv.indexOf('--lang');
const LANG = li > 0 ? process.argv[li + 1] : 'zh-TW';
if (!['zh-TW', 'en'].includes(LANG)) { console.error(`unknown --lang ${LANG}`); process.exit(2); }

// ── anchors: every coordinate derives from these ─────────────────────────────
const W = 230, H = 72, PITCH = 330, MIN_GAP = 90;
const X0 = 40 + W / 2;
const MARK = 10;                       // arrowhead length; terminal run >= 1.5 * MARK
const ROWX = 24 + H / 2;               // the two exits above the main rows
const ROWA = ROWX + H + 110;           // steps 1-4, left to right
const ROWI = ROWA + H + 90;            // inline mode, between the rows
const ROWB = ROWI + H + 90;            // steps 5-8, right to left (a snake)
const LEGEND_Y = ROWB + H / 2 + 44;
const ROWS = { X: ROWX, A: ROWA, I: ROWI, B: ROWB };

const C = {
  ink: '#1f2328', mute: '#57606a', bg: '#ffffff', accent: '#0969da', side: '#6e7781',
  ext: ['#eef1f4', '#57606a'], step: ['#ddeafb', '#3b74c9'],
};

const TEXT = {
  'zh-TW': {
    title: '安裝流程',
    legend: ['主路徑：照編號讀', '分支（三條出口）'],
    S1: ['取得檔案並讀取', '檔案先到你的電腦・再讀'], S2: ['找出設定資料夾', '看環境變數，不問你'],
    S3: ['唯讀盤點', '指令檔・種子資料夾・匯入'], S4: ['找衝突', '你已寫過的主題'],
    S5: ['出示計畫與問題', '你說好才動手'], S6: ['寫入', '複製檔案・附加到末尾'],
    S7: ['記錄', 'install-record.json'], S8: ['驗證並回報', '雜湊・一個區塊・新 session'],
    X1: ['改走升級（第 C 部分）', '已安裝過，不重裝'], INL: ['內嵌模式', '區塊內放 core.md 全文'],
    X2: ['沿用你原本那一行', '該題的偏好行不寫入'],
    eX1: '已有 bache-seed 資料夾', eINL: '不支援 @path 匯入', eX2: '你已寫過該主題',
  },
  en: {
    title: 'Install flow',
    legend: ['main path: read by number', 'branch (the three exits)'],
    S1: ['Get the files, then read', 'files on your machine first'], S2: ['Find the config home', 'read the env var, never ask'],
    S3: ['Inventory (read-only)', 'file · seed folder · imports'], S4: ['Find conflicts', 'topics you already wrote'],
    S5: ['Plan and questions', 'you say yes before any write'], S6: ['Write', 'copy files · append to the end'],
    S7: ['Record', 'install-record.json'], S8: ['Verify, then report', 'hashes · one block · new session'],
    X1: ['Go to Part C: upgrade', 'already installed: no reinstall'], INL: ['Inline mode', 'the block holds core.md text'],
    X2: ['Keep your own line', "that question's line is left out"],
    eX1: 'seed folder already exists', eINL: 'no @path import support', eX2: 'you already wrote on that topic',
  },
};
const T = TEXT[LANG];

const SRC = 'seed/SETUP-AND-UPGRADE.md';
// kind: step | ext. col/row place the node; src = the shipped passage each node depicts.
const nodes = [
  { id: 'S1', kind: 'step', col: 0, row: 'A', n: 1, src: `${SRC} Part B step 1` },
  { id: 'S2', kind: 'step', col: 1, row: 'A', n: 2, src: `${SRC} Part B step 2; A1` },
  { id: 'S3', kind: 'step', col: 2, row: 'A', n: 3, src: `${SRC} Part B step 3` },
  { id: 'S4', kind: 'step', col: 3, row: 'A', n: 4, src: `${SRC} Part B step 4` },
  { id: 'S5', kind: 'step', col: 3, row: 'B', n: 5, src: `${SRC} Part B step 5; A5, A6` },
  { id: 'S6', kind: 'step', col: 2, row: 'B', n: 6, src: `${SRC} Part B step 6; A2, A4` },
  { id: 'S7', kind: 'step', col: 1, row: 'B', n: 7, src: `${SRC} Part B step 7; A8` },
  { id: 'S8', kind: 'step', col: 0, row: 'B', n: 8, src: `${SRC} Part B step 8; A9` },
  { id: 'X1', kind: 'ext', col: 2, row: 'X', src: `${SRC} Part B step 3 ("then stop: this is Part C"); Part C` },
  { id: 'X2', kind: 'ext', col: 3, row: 'X', src: `${SRC} Part B step 4 ("the owner's line stands")` },
  { id: 'INL', kind: 'ext', col: 2, row: 'I', src: `${SRC} Part B step 3 (no import support: inline mode) and step 6 (Inline mode)` },
];

function geom(n0) {
  const n = { ...n0, name: T[n0.id][0], role: T[n0.id][1] };
  const cx = X0 + n.col * PITCH, cy = ROWS[n.row];
  return { ...n, cx, cy, w: W, h: H, l: cx - W / 2, r: cx + W / 2, t: cy - H / 2, b: cy + H / 2 };
}

// kind: main (accent) | side (grey). Points are the orthogonal polyline, tip last.
function edgesOf(N) {
  const n = (id) => N[id];
  const A = ROWA, B = ROWB;
  return [
    { id: 'e1', kind: 'main', from: 'S1', to: 'S2', pts: [[n('S1').r, A], [n('S2').l, A]], src: `${SRC} Part B step 1 -> 2` },
    { id: 'e2', kind: 'main', from: 'S2', to: 'S3', pts: [[n('S2').r, A], [n('S3').l, A]], src: 'step 2 -> 3' },
    { id: 'e3', kind: 'main', from: 'S3', to: 'S4', pts: [[n('S3').r, A], [n('S4').l, A]], src: 'step 3 -> 4' },
    { id: 'e4', kind: 'main', from: 'S4', to: 'S5', pts: [[n('S4').cx, n('S4').b], [n('S5').cx, n('S5').t]], src: 'step 4 -> 5' },
    { id: 'e5', kind: 'main', from: 'S5', to: 'S6', pts: [[n('S5').l, B], [n('S6').r, B]], src: 'step 5 -> 6' },
    { id: 'e6', kind: 'main', from: 'S6', to: 'S7', pts: [[n('S6').l, B], [n('S7').r, B]], src: 'step 6 -> 7' },
    { id: 'e7', kind: 'main', from: 'S7', to: 'S8', pts: [[n('S7').l, B], [n('S8').r, B]], src: 'step 7 -> 8' },
    { id: 'x1', kind: 'side', text: T.eX1, from: 'S3', to: 'X1', pts: [[n('S3').cx, n('S3').t], [n('X1').cx, n('X1').b]], src: `${SRC} Part B step 3: a seed folder already exists` },
    { id: 'x2', kind: 'side', text: T.eX2, from: 'S4', to: 'X2', pts: [[n('S4').cx, n('S4').t], [n('X2').cx, n('X2').b]], src: `${SRC} Part B step 4: a topic the owner already wrote about` },
    { id: 'i1', kind: 'side', text: T.eINL, from: 'S3', to: 'INL', pts: [[n('S3').cx, n('S3').b], [n('INL').cx, n('INL').t]], src: `${SRC} Part B step 3: no @path import support` },
    { id: 'i2', kind: 'side', from: 'INL', to: 'S6', pts: [[n('INL').cx, n('INL').b], [n('S6').cx, n('S6').t]], src: `${SRC} Part B step 6: inline mode replaces the managed block's middle line` },
  ];
}

const textW = (s) => [...s].reduce((a, ch) => a + (/[⺀-￿]/.test(ch) ? 14 : 7.6), 0);
const len = ([a, b]) => Math.abs(b[0] - a[0]) + Math.abs(b[1] - a[1]);
const segsOf = (e) => e.pts.slice(1).map((q, i) => [e.pts[i], q]);
function chipOf(e) {
  const [a, b] = segsOf(e).reduce((best, s) => (len(s) > len(best) ? s : best));
  const w = textW(e.text) + 20;
  const x = (a[0] + b[0]) / 2, y = (a[1] + b[1]) / 2;
  return { x, y, w, h: 22, seg: [a, b], l: x - w / 2, r: x + w / 2, t: y - 11, b: y + 11 };
}

// ── model asserts (determinable from the model: FAIL) ─────────────────────────
function asserts(N, E) {
  const fail = [];
  const nodesL = Object.values(N);
  const inside = (p, r) => p[0] > r.l && p[0] < r.r && p[1] > r.t && p[1] < r.b;
  const onBorder = (p, n) => {
    const onX = p[0] >= n.l && p[0] <= n.r, onY = p[1] >= n.t && p[1] <= n.b;
    return (onX && (p[1] === n.t || p[1] === n.b)) || (onY && (p[0] === n.l || p[0] === n.r));
  };
  for (const e of E) {
    const segs = segsOf(e);
    for (const [a, b] of segs) if (a[0] !== b[0] && a[1] !== b[1]) fail.push(`${e.id}: diagonal segment`);
    if (!onBorder(e.pts[0], N[e.from])) fail.push(`${e.id}: start not on ${e.from}'s border`);
    if (!onBorder(e.pts.at(-1), N[e.to])) fail.push(`${e.id}: tip not on ${e.to}'s border`);
    if (len(segs.at(-1)) < 1.5 * MARK) fail.push(`${e.id}: terminal run ${len(segs.at(-1))} < ${1.5 * MARK} (squeezed head)`);
    for (const [a, b] of segs) for (const n of nodesL) {
      if (n.id === e.from || n.id === e.to) continue;
      const mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
      const hit = a[0] === b[0]
        ? a[0] > n.l && a[0] < n.r && Math.max(a[1], b[1]) > n.t && Math.min(a[1], b[1]) < n.b
        : a[1] > n.t && a[1] < n.b && Math.max(a[0], b[0]) > n.l && Math.min(a[0], b[0]) < n.r;
      if (hit || inside(mid, n)) fail.push(`${e.id}: runs through ${n.id}`);
    }
    if (e.text) {
      const c = chipOf(e), [a, b] = c.seg;
      const vert = a[0] === b[0];
      const lo = vert ? Math.min(a[1], b[1]) : Math.min(a[0], b[0]);
      const hi = vert ? Math.max(a[1], b[1]) : Math.max(a[0], b[0]);
      const cl = vert ? c.t : c.l, ch = vert ? c.b : c.r;
      if (cl - lo < 14 || hi - ch < 14) fail.push(`${e.id}: chip clearance ${Math.min(cl - lo, hi - ch)} < 14`);
      for (const n of nodesL) if (c.l < n.r && c.r > n.l && c.t < n.b && c.b > n.t) fail.push(`${e.id}: chip on ${n.id}`);
      for (const f of E) {
        if (f.id === e.id || !f.text) continue;
        const d = chipOf(f);
        if (c.l < d.r && c.r > d.l && c.t < d.b && c.b > d.t) fail.push(`${e.id}/${f.id}: chips overlap`);
      }
    }
  }
  // two edges never cross (the layout is drawn crossing-free); shared endpoints are joins
  for (const A of E) for (const B of E) {
    if (A.id >= B.id) continue;
    for (const [a, b] of segsOf(A)) for (const [c, d] of segsOf(B)) {
      const av = a[0] === b[0], cv = c[0] === d[0];
      if (av === cv) continue;
      const [v1, v2, h1, h2] = av ? [a, b, c, d] : [c, d, a, b];
      const x = v1[0], y = h1[1];
      const inV = y > Math.min(v1[1], v2[1]) && y < Math.max(v1[1], v2[1]);
      const inH = x > Math.min(h1[0], h2[0]) && x < Math.max(h1[0], h2[0]);
      if (inV && inH) fail.push(`${A.id}/${B.id}: cross at ${x},${y}`);
    }
  }
  // parallel runs of different edges: >= 20 apart, never on top of each other
  for (const A of E) for (const B of E) {
    if (A.id >= B.id) continue;
    for (const [a, b] of segsOf(A)) for (const [c, d] of segsOf(B)) {
      const bothV = a[0] === b[0] && c[0] === d[0], bothH = a[1] === b[1] && c[1] === d[1];
      if (!bothV && !bothH) continue;
      const gap = bothV ? Math.abs(a[0] - c[0]) : Math.abs(a[1] - c[1]);
      const [p1, p2] = bothV ? [[a[1], b[1]], [c[1], d[1]]] : [[a[0], b[0]], [c[0], d[0]]];
      const overlap = Math.min(Math.max(...p1), Math.max(...p2)) - Math.max(Math.min(...p1), Math.min(...p2));
      if (overlap > 0 && gap > 0 && gap < 20) fail.push(`${A.id}/${B.id}: parallel ${gap}px apart`);
      if (overlap > 0 && gap === 0) fail.push(`${A.id}/${B.id}: drawn on top of each other for ${overlap}px`);
    }
  }
  // spacing budget: nodes next to each other on one row keep a gap
  for (const a of nodesL) for (const b of nodesL) {
    if (a.id >= b.id || a.row !== b.row) continue;
    const gap = Math.max(a.l, b.l) - Math.min(a.r, b.r);
    if (gap < MIN_GAP) fail.push(`${a.id}/${b.id}: gap ${gap} < ${MIN_GAP}`);
  }
  // nodes never overlap
  for (const a of nodesL) for (const b of nodesL) {
    if (a.id >= b.id) continue;
    if (a.l < b.r && a.r > b.l && a.t < b.b && a.b > b.t) fail.push(`${a.id}/${b.id}: overlap`);
  }
  return fail;
}

// ── emit ──────────────────────────────────────────────────────────────────────
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const FONT = `font-family="'Segoe UI','Microsoft JhengHei','Noto Sans TC',sans-serif"`;

function emit(N, E, canvas) {
  const o = [];
  o.push(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${canvas.w} ${canvas.h}" width="${canvas.w}" height="${canvas.h}" role="img" aria-labelledby="t d" ${FONT}>`);
  o.push(`<title id="t">${esc(T.title)}</title>`);
  o.push(`<desc id="d">${esc(nodes.filter((x) => x.n).map((x) => `${x.n}. ${T[x.id][0]}`).join(' → '))}</desc>`);
  o.push(`<defs>${['main', 'side'].map((k) => `<marker id="m-${k}" viewBox="0 0 10 8" refX="10" refY="4" markerWidth="${MARK}" markerHeight="8" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 4L0 8z" fill="${{ main: C.accent, side: C.side }[k]}"/></marker>`).join('')}</defs>`);
  o.push(`<rect width="100%" height="100%" fill="${C.bg}"/>`);
  const style = { main: `stroke="${C.accent}" stroke-width="2.25"`, side: `stroke="${C.side}" stroke-width="1.5"` };
  for (const e of E) o.push(`<path data-edge="${e.id}" data-kind="${e.kind}" d="M${e.pts.map((p) => p.join(' ')).join('L')}" fill="none" ${style[e.kind]} marker-end="url(#m-${e.kind})"/>`);
  for (const n of Object.values(N)) {
    const [fill, stroke] = C[n.kind];
    const rx = n.kind === 'ext' ? n.h / 2 : 8;
    o.push(`<rect data-node="${n.id}" x="${n.l}" y="${n.t}" width="${n.w}" height="${n.h}" rx="${rx}" fill="${fill}" stroke="${stroke}" stroke-width="1.5"/>`);
    o.push(`<text data-name="${n.id}" x="${n.cx}" y="${n.cy - 4}" text-anchor="middle" font-size="18" font-weight="600" fill="${C.ink}">${esc(n.name)}</text>`);
    o.push(`<text data-role="${n.id}" x="${n.cx}" y="${n.cy + 19}" text-anchor="middle" font-size="13" fill="${C.mute}">${esc(n.role)}</text>`);
    if (n.n) {
      o.push(`<g data-badge="${n.id}"><circle cx="${n.l + 4}" cy="${n.t + 4}" r="14" fill="${C.accent}"/><text x="${n.l + 4}" y="${n.t + 9.5}" text-anchor="middle" font-size="15" font-weight="700" fill="#ffffff">${n.n}</text></g>`);
    }
  }
  for (const e of E) {
    if (!e.text) continue;
    const c = chipOf(e);
    o.push(`<g data-chip="${e.id}"><rect x="${c.l}" y="${c.t}" width="${c.w}" height="${c.h}" rx="11" fill="#ffffff" stroke="${C.side}" stroke-width="1"/><text x="${c.x}" y="${c.y + 5}" text-anchor="middle" font-size="14" fill="${C.mute}">${esc(e.text)}</text></g>`);
  }
  let lx = 40;
  ['main', 'side'].forEach((k, i) => {
    const label = T.legend[i];
    o.push(`<path data-legend="${k}" d="M${lx} ${LEGEND_Y}L${lx + 36} ${LEGEND_Y}" fill="none" ${style[k]} marker-end="url(#m-${k})"/>`);
    o.push(`<text x="${lx + 46}" y="${LEGEND_Y + 5}" font-size="14" fill="${C.mute}">${esc(label)}</text>`);
    lx += 46 + textW(label) + 40;
  });
  o.push('</svg>');
  return o.join('\n') + '\n';
}

function model(mutate) {
  const N = Object.fromEntries(nodes.map((n) => [n.id, geom(mutate?.node?.(n) ?? n)]));
  let E = edgesOf(N);
  if (mutate?.edges) E = mutate.edges(E, N);
  const xr = Math.max(...E.flatMap((e) => e.pts.map((p) => p[0])), ...Object.values(N).map((n) => n.r));
  const canvas = { w: xr + 40, h: LEGEND_Y + 30 };
  return { N, E, canvas };
}

const arg = process.argv.slice(2).find((a) => a === '--mapping' || a === '--selftest');
if (arg === '--mapping') {
  console.log('| node | step it depicts | source |\n|---|---|---|');
  for (const n of nodes) console.log(`| ${T[n.id][0]} | ${n.n ? `Part B step ${n.n}` : 'exit'} | ${n.src} |`);
  const { N, E } = model();
  console.log('\n| edge | from -> to | source |\n|---|---|---|');
  for (const e of E) console.log(`| ${e.id}${e.text ? ` ${e.text}` : ''} | ${N[e.from].name} -> ${N[e.to].name} | ${e.src} |`);
} else if (arg === '--selftest') {
  // known-bad controls: each must produce a FAIL naming ITS class; the known-good model must be quiet
  const controls = [
    ['near-coincident neighbour (gap < MIN_GAP)', { node: (n) => (n.id === 'S6' ? { ...n, col: 2.7 } : n) }, /^S5\/S6: gap .* < 90/],
    ['squeezed arrowhead', { edges: (E, N) => E.map((e) => (e.id === 'e4' ? { ...e, pts: [[N.S4.cx, N.S4.b], [N.S4.cx, N.S5.t - 8], [N.S4.cx, N.S5.t]] } : e)) }, /^e4: terminal run 8 /],
    ['edge through a node', { edges: (E, N) => E.map((e) => (e.id === 'e2' ? { ...e, to: 'S4', pts: [[N.S2.r, ROWA], [N.S4.l, ROWA]] } : e)) }, /^e2: runs through S3/],
    ['crossing edges', { edges: (E, N) => [...E, { id: 'x9', kind: 'side', from: 'S1', to: 'S5', pts: [[N.S1.cx, N.S1.b], [N.S1.cx, (N.S3.b + N.INL.t) / 2], [N.S5.cx, (N.S3.b + N.INL.t) / 2], [N.S5.cx, N.S5.t]] }] }, /^i1\/x9: cross at/],
    ['two lines drawn on top of each other', { edges: (E) => [...E, { ...E.find((e) => e.id === 'e1'), id: 'x8', kind: 'side' }] }, /^e1\/x8: drawn on top/],
    ['exit node dropped onto a step', { node: (n) => (n.id === 'X1' ? { ...n, row: 'A' } : n) }, /^S3\/X1: overlap/],
  ];
  let bad = 0;
  for (const [name, m, re] of controls) {
    const { N, E } = model(m);
    const fail = asserts(N, E);
    const ok = fail.some((f) => re.test(f));
    console.log(`${ok ? 'fires' : 'SILENT'}  ${name}${ok ? `  (${fail.find((f) => re.test(f))})` : `  (got: ${fail.join('; ') || 'nothing'})`}`);
    if (!ok) bad++;
  }
  const { N, E } = model();
  const clean = asserts(N, E);
  console.log(`${clean.length ? 'FALSE ALARM' : 'quiet'}  known-good model (${clean.length} FAIL)${clean.length ? ': ' + clean.join('; ') : ''}`);
  process.exit(bad || clean.length ? 2 : 0);
} else {
  const { N, E, canvas } = model();
  const fail = asserts(N, E);
  for (const f of fail) console.log(`FAIL ${f}`);
  const out = path.join(HERE, `flow.${LANG}.svg`);
  fs.writeFileSync(out, emit(N, E, canvas));
  console.log(`${fail.length} FAIL · ${Object.keys(N).length} nodes · ${E.length} edges · canvas ${canvas.w}x${canvas.h} -> ${path.relative(process.cwd(), out)}`);
  process.exit(fail.length ? 1 : 0);
}
