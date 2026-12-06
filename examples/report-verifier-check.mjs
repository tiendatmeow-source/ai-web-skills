// Real-browser smoke test for the report-verifier web app.
// Usage: node examples/report-verifier-check.mjs http://localhost:8000/examples/report-verifier.html
import { chromium } from '@playwright/test';
import { mkdirSync } from 'node:fs';

const url = process.argv[2] || 'http://localhost:8000/examples/report-verifier.html';
mkdirSync('screenshots', { recursive: true });
const browser = await chromium.launch();
const errors = [];

try {
  for (const viewport of [
    { name: 'desktop-1440', width: 1440, height: 900 },
    { name: 'mobile-390', width: 390, height: 844 },
  ]) {
    const page = await browser.newPage({ viewport });
    page.on('pageerror', error => errors.push(`${viewport.name}: ${error}`));
    page.on('console', message => { if (message.type() === 'error') errors.push(`${viewport.name}: ${message.text()}`); });
    page.on('requestfailed', request => errors.push(`${viewport.name}: request failed ${request.url()}`));
    await page.goto(url, { waitUntil: 'networkidle' });
    await page.screenshot({ path: `screenshots/report-verifier-${viewport.name}.png`, fullPage: true });
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth);
    if (overflow) errors.push(`${viewport.name}: horizontal overflow`);
    console.log(`[${viewport.name}] loaded; horizontal overflow: ${overflow}`);

    if (viewport.name === 'desktop-1440') {
      await page.getByRole('button', { name: 'Nạp ví dụ' }).click();
      await page.getByRole('button', { name: 'Kiểm chứng báo cáo' }).click();
      await page.getByRole('heading', { name: 'ĐẠT' }).waitFor();
      console.log('[demo] valid example verdict: ĐẠT');

      const report = await page.locator('#reportInput').inputValue();
      const tampered = report.replace(/([a-f0-9]{64})/i, '0'.repeat(64));
      await page.locator('#reportInput').fill(tampered);
      await page.getByRole('button', { name: 'Kiểm chứng báo cáo' }).click();
      await page.getByRole('heading', { name: 'CHƯA ĐẠT' }).waitFor();
      console.log('[tamper] wrong page hash verdict: CHƯA ĐẠT');
    }
    await page.close();
  }
} finally {
  await browser.close();
}

if (errors.length) {
  errors.forEach(error => console.error('[FAIL]', error));
  process.exitCode = 1;
} else {
  console.log('PASS: report verifier browser smoke test and responsive checks clean.');
}
