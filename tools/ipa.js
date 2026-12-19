'use strict';
/*
 * Ueguden 规范统一版：纯读音函数（不读文件、不写文件）。
 * 依据 spec/ueguden-v1.json 与《维古登语修订方案》§4.1 七步流程的试算实现。
 * 词典登记例外优先。无重音符号的多音节输出表示尚待试听核定，不冒充定稿。
 */
const EXCEPTIONS = {
  'açoen': 'ˈa.so.ən', 'amikoelf': 'a.mi.kʰoˈelf', 'foedus': 'foˈedus',
  'oboediar': 'oˈbo.e.djaɹ', 'oboedientli': 'o.bo.e.diˈentʰ.li',
  'poema': 'poˈe.ma', 'poena': 'poˈena', 'poesis': 'poˈesis'
};
const VM = { a: 'a', e: 'e', i: 'i', o: 'o', u: 'u', æ: 'æ', ø: 'ø', å: 'ɔː', ã: 'ɐ̃', ŭ: 'ʌ', á: 'aː', é: 'eː', í: 'iː', ó: 'oː', ú: 'uː', ǽ: 'æː', à: 'a', ò: 'o' };
const VOW = 'aeiouæøåãʌáéíóúǽàò';
const isV = c => VOW.includes(c);
const BASIC = { b: 'b', c: 'k', ç: 's', d: 'd', f: 'f', g: 'ɡ', h: 'h', j: 'd͡ʒ', k: 'kʰ', l: 'l', m: 'm', n: 'n', p: 'p', r: 'r', s: 's', t: 'tʰ', v: 'v', w: 'w', y: 'j', z: 'z', ĉ: 'tʃ' };

function graphemes(chunk, allowLoans = true) {
  const out = [];
  const multi = ['shch', 'qu', 'ph', 'sh'];
  if (allowLoans) multi.push('bh', 'dh', 'nh');
  for (let i = 0; i < chunk.length;) {
    const g = multi.find(x => chunk.startsWith(x, i));
    if (g) { out.push(g); i += g.length; } else { out.push(chunk[i]); i++; }
  }
  return out;
}

function nucleusPositions(gs) {
  return gs.map((g, i) => isV(g) ? i : -1).filter(i => i >= 0);
}

function stressIndex(gs) {
  const n = nucleusPositions(gs);
  if (!n.length) return -1;
  if (n.length === 1) return n[0];
  const pen = n[n.length - 2];
  if (n.length === 2) return n[0];
  const v = gs[pen];
  let heavy = ['á', 'é', 'í', 'ó', 'ú', 'ǽ', 'å', 'ã'].includes(v);
  // 近似的重量判断：倒数第二核后紧接辅音为闭音节；长核已计重。
  if (!heavy && pen + 1 < gs.length && !isV(gs[pen + 1])) heavy = true;
  return heavy ? pen : n[n.length - 3];
}

function phonemesForChunk(chunk, opts = {}) {
  const gs = graphemes(chunk, opts.allowLoans !== false);
  let out = '';
  for (let i = 0; i < gs.length; i++) {
    const c = gs[i], prev = gs[i - 1], next = gs[i + 1];
    if (c === 'ph') out += 'f';
    else if (c === 'shch') out += 'ʃːʲ';
    else if (c === 'sh') out += 'ʃ';
    else if (c === 'qu') out += 'ku';
    else if (c === 'bh') out += 'bʰ';
    else if (c === 'dh') out += 'dʰ';
    else if (c === 'nh') out += 'ɲ';
    else if (c === 'x') out += 'ks';
    else if (c === 'r') {
      if (next && isV(next)) out += (prev && !isV(prev)) ? 'r' : 'ʁ';
      else out += 'ɹ';
    } else if (c === 'n') out += (next === 'k' || next === 'g') ? 'ŋ' : 'n';
    else if (VM[c]) out += VM[c];
    else if (BASIC[c]) out += BASIC[c];
    else out += c;
  }
  if (!gs.some(g => isV(g)) && !opts.noSyllabic) out = out.replace(/l/g, 'l̩');
  return out;
}

/** 只听音段（不含重音符号）的辅助函数，供对照与调试。 */
function segments(form, opts = {}) {
  const lower = form.normalize('NFC').toLowerCase();
  let out = opts.morphemes && opts.morphemes.length
    ? opts.morphemes.map(m => phonemesForChunk(m.toLowerCase(), opts)).join('')
    : phonemesForChunk(lower, opts);
  if (!opts.morphemes) {
    if (lower.endsWith('ia') && lower.length > 2) out = out.replace(/ia$/, 'i.ja');
    if (lower.endsWith('oe')) out = out.replace(/oe$/, 'oə');
  }
  out = out.replace(/oë/g, 'o.ə');
  return out;
}

/**
 * 读音候选。opts.morphemes 给出词素分段时，每段独立最长匹配，禁止跨段 ph。
 * 例：segments('daph') = 'daf'；segments('mlnk') = 'ml̩ŋk'；
 * toIpa('poema') 读取词典已登记例外 /poˈe.ma/。
 * 重音为按提案试算的候选；多音节未入例外表者均需逐条试听/人工复核。
 */
function toIpa(form, opts = {}) {
  const lower = form.normalize('NFC').toLowerCase();
  if (EXCEPTIONS[lower]) return '/' + EXCEPTIONS[lower] + '/';
  const gs = graphemes(lower, opts.allowLoans !== false);
  const n = nucleusPositions(gs);
  let raw = segments(lower, opts);
  const si = stressIndex(gs);
  // 单音节不标重音（词典惯例）；无元音（成音节 l）也不标。
  if (n.length <= 1 || si < 0 || opts.morphemes) return '/' + raw + '/';
  let onset = si;
  while (onset > 0 && !isV(gs[onset - 1])) onset--;
  const before = segments(gs.slice(0, onset).join(''), { ...opts, noSyllabic: true });
  const after = segments(gs.slice(onset).join(''), opts);
  // 后缀 -ia 的变换在切分后仍需保留。
  let marked = before + 'ˈ' + after;
  if (lower.endsWith('ia') && lower.length > 2) marked = marked.replace(/ia$/, 'i.ja');
  if (lower.endsWith('oe')) marked = marked.replace(/oe$/, 'oə');
  return '/' + marked + '/';
}

module.exports = { EXCEPTIONS, VM, graphemes, phonemesForChunk, stressIndex, segments, toIpa };
