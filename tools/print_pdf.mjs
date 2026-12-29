// Print an HTML file to PDF with Chromium. Page size and margins come from the CSS @page rules.
import { createRequire } from 'module';
import { pathToFileURL } from 'url';
const { chromium } = createRequire(import.meta.url)('playwright');
const [, , src, out] = process.argv;
const browser = await chromium.launch();
const page = await browser.newPage();
await page.goto(pathToFileURL(src).href, { waitUntil: 'load', timeout: 180000 });
await page.evaluate(() => document.fonts.ready);
await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true, outline: true, tagged: true, timeout: 300000 });
await browser.close();
