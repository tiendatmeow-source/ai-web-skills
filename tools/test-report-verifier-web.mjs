#!/usr/bin/env node
/** Smoke-test the standalone browser verifier with a tiny DOM stub. No npm dependencies. */
import fs from 'node:fs';
import vm from 'node:vm';
import { webcrypto } from 'node:crypto';
import { TextEncoder } from 'node:util';

const page = new URL('../examples/report-verifier.html', import.meta.url);
const source = fs.readFileSync(page, 'utf8');
const match = source.match(/<script>([\s\S]*?)<\/script>/);
if (!match) throw new Error('Could not locate inline verifier script');

function element() {
  const e = {
    value: '', textContent: '', innerHTML: '', className: '', disabled: false,
    dataset: {}, files: [], listeners: {},
    classList: { contains(token) { return e.className.split(/\s+/).includes(token); } },
    addEventListener(name, fn) { e.listeners[name] = fn; },
    scrollIntoView() {},
  };
  return e;
}
const selectors = [
  '#pageInput', '#reportInput', '#result', '#liveStatus', '#verifyBtn',
  '#clearBtn', '#sampleBtn', '#pageFile', '#reportFile', '#pageMeta', '#reportMeta',
];
const nodes = Object.fromEntries(selectors.map(s => [s, element()]));
const document = {
  querySelector(selector) { return nodes[selector] || (nodes[selector] = element()); },
  createElement() { return { click() {}, set href(_) {}, set download(_) {} }; },
};
const context = { document, crypto: webcrypto, TextEncoder, Uint8Array, Blob, URL, Date, console };
vm.runInNewContext(match[1], context, { filename: 'report-verifier.inline.js' });

function expect(name, ok) {
  if (!ok) throw new Error(`FAIL: ${name}`);
  console.log(`[PASS] ${name}`);
}

await nodes['#sampleBtn'].listeners.click();
await nodes['#verifyBtn'].listeners.click();
expect('synthetic passing sample returns ĐẠT', nodes['#result'].dataset.verdict === 'ĐẠT');

nodes['#pageInput'].value += '<!-- tampered -->';
await nodes['#verifyBtn'].listeners.click();
expect('changed page fails the reported SHA-256', nodes['#result'].dataset.verdict === 'CHƯA ĐẠT');

await nodes['#sampleBtn'].listeners.click();
nodes['#reportInput'].value = nodes['#reportInput'].value.replace('0 FAIL, 0 WARN, 21 PASS', '4 FAIL, 2 WARN, 15 PASS');
await nodes['#verifyBtn'].listeners.click();
expect('false checker claim fails', nodes['#result'].dataset.verdict === 'CHƯA ĐẠT');

console.log('\n3/3 browser-verifier smoke tests passed.');
