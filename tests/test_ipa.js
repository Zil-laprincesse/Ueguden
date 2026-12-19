'use strict';
// 运行：node tests/test_ipa.js
const assert = require('assert');
const ipa = require('../tools/ipa.js');

let n = 0;
function check(name, fn) { fn(); n++; console.log('ok', n, name); }

check('ph 词素内一律 /f/', () => {
  assert.strictEqual(ipa.segments('daph'), 'daf');
  assert.strictEqual(ipa.segments('yaph'), 'jaf');
  assert.strictEqual(ipa.segments('pha'), 'fa');
});
check('禁跨词素边界自动合读 p+h', () => {
  assert.strictEqual(ipa.segments('tapha', { morphemes: ['tap', 'ha'] }), 'tʰapha');
  assert.ok(!ipa.segments('tapha', { morphemes: ['tap', 'ha'] }).includes('f'));
});
check('g=/ɡ/, j=/d͡ʒ/, c=/k/, k=/kʰ/', () => {
  assert.strictEqual(ipa.segments('gaj'), 'ɡad͡ʒ');
  assert.strictEqual(ipa.segments('kac'), 'kʰak');
});
check('mlnk 的无元音 l 成核，n 在 k 前同化', () => {
  const s = ipa.segments('mlnk');
  assert.ok(s.includes('l̩'));
  assert.ok(s.includes('ŋ'));
});
check('-ia 词缀读 /i.ja/', () => {
  const s = ipa.segments('daphgeia');
  assert.ok(s.endsWith('i.ja'), s);
});
check('词典已登记例外优先：poema /poˈe.ma/', () => {
  assert.strictEqual(ipa.toIpa('poema'), '/poˈe.ma/');
});
check('作者第二轮：撤销 làng 例外，à=/a/、n+g=ŋɡ', () => {
  assert.strictEqual(ipa.segments('lànga'), 'laŋɡa');
  assert.strictEqual(ipa.toIpa('lànga'), '/ˈlaŋɡa/');
  assert.strictEqual(ipa.toIpa('làng'), '/laŋɡ/');
  assert.ok(!ipa.toIpa('lànga').includes('æ'));
});
check('r 三值规则', () => {
  assert.ok(ipa.segments('rogam').includes('ʁ'));
  assert.ok(ipa.segments('daph').endsWith('f'));
  assert.ok(ipa.segments('kra').includes('r'));
});
check('重音例：双音节首核、单音节不标', () => {
  assert.strictEqual(ipa.toIpa('daph'), '/daf/');
  assert.ok(ipa.toIpa('toki').includes('ˈ'));
});
console.log(`\n${n} 项读音测试通过`);
