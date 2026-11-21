import { createRequire } from 'node:module';
import { readFile, writeFile, mkdir } from 'node:fs/promises';
import path from 'node:path';
import assert from 'node:assert/strict';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const root = process.cwd();
const out = path.join(root, 'outputs/g01_g10');
await mkdir(out, { recursive: true });
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1360, height: 960 }, deviceScaleFactor: 1 });
const errors = [];
page.on('pageerror', error => errors.push(String(error)));
try {
  await page.goto('http://127.0.0.1:5000', { waitUntil: 'networkidle' });
  await page.screenshot({ path: path.join(out, 'web_home.png'), fullPage: true });
  await page.locator('#image').setInputFiles(path.join(root, 'data/oxford/image_00003.jpg'));
  await page.locator('#submit').click();
  await page.locator('#prediction').waitFor({ state: 'visible', timeout: 120000 });
  assert.equal(await page.locator('#top-five li').count(), 5);
  const browserTimeText = await page.locator('#response-time').textContent();
  await page.screenshot({ path: path.join(out, 'web_result.png'), fullPage: true });
  const fixture = JSON.parse(await readFile(path.join(out, 'TC07_response.json'), 'utf8'));
  // The specific OOD file was selected by the archived threshold check in check_demo.py.
  const tests = JSON.parse(await readFile(path.join(out, 'web_tests.json'), 'utf8'));
  const oodFile = tests.cases.find(item => item.id === 'TC07').note;
  await page.locator('#image').setInputFiles(path.join(root, 'data/ood/non_flower', oodFile));
  await page.locator('#submit').click();
  await page.locator('#warning').waitFor({ state: 'visible', timeout: 120000 });
  await page.screenshot({ path: path.join(out, 'web_warning.png'), fullPage: true });
  await page.locator('#image').setInputFiles({ name: 'bad.jpg', mimeType: 'image/jpeg', buffer: Buffer.from('bad image') });
  await page.locator('#submit').click();
  await page.locator('#error').waitFor({ state: 'visible', timeout: 120000 });
  await page.screenshot({ path: path.join(out, 'web_error.png'), fullPage: true });
  await page.setViewportSize({ width: 390, height: 844 });
  await page.screenshot({ path: path.join(out, 'web_mobile.png'), fullPage: true });
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth), false);
  assert.deepEqual(errors, []);
  await writeFile(path.join(out, 'browser_checks.json'), JSON.stringify({
    home: true, top5_rows: 5, warning: true, error: true,
    mobile_no_horizontal_overflow: true, console_errors: errors,
    browser: await browser.version(), browser_response_time_example: browserTimeText,
  }, null, 2));
  console.log('Browser flows and mobile width verified');
} finally {
  await browser.close();
}
