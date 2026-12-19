'use strict';
/*
 * 显式导出入口：只 import 纯函数 tools/ipa.js，不顺手改写词典或网页。
 * 用法：node tools/gen_ipa.js --write
 * 产物：spec/ipa-candidates.csv（候选读音，不自动写入正式词典）。
 */
const fs = require('fs');
const path = require('path');
const { toIpa } = require('./ipa.js');
const root = path.resolve(__dirname, '..');
const data = JSON.parse(fs.readFileSync(path.join(root, 'dictionary', 'ueguden_dict.json'), 'utf8'));
const write = process.argv.includes('--write');
const needs = data.entries.filter(e => e.ipa_status || e.pronunciation_exception || ['doktrino', 'projekciilo'].includes(e.word));
const esc = s => '"' + String(s).replace(/"/g, '""') + '"';
const lines = ['uid,n,word,current_ipa,generated_candidate,status'];
for (const e of needs) {
  lines.push([e.uid, e.n, e.word, e.ipa, toIpa(e.word), e.ipa_status ? '待试听重定' : '候选仅比对，不自动替换'].map(esc).join(','));
}
if (write) {
  fs.writeFileSync(path.join(root, 'spec', 'ipa-candidates.csv'), '\ufeff' + lines.join('\n') + '\n', 'utf8');
  console.log(`已导出 ${needs.length} 条读音候选到 spec/ipa-candidates.csv；正式词典未修改。`);
} else {
  console.log(`dry-run：${needs.length} 条候选；加 --write 才导出 CSV，且不会自动改词典。`);
  for (const l of lines.slice(1, 8)) console.log(l);
}
