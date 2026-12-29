// Render every diagram listed in <cache>/diagrams.json to <cache>/<key>.svg. Existing files are reused.
import fs from 'fs';
import path from 'path';
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const cache = process.argv[2];
const todo = Object.entries(JSON.parse(fs.readFileSync(path.join(cache, 'diagrams.json'), 'utf8')))
  .filter(([k]) => !fs.existsSync(path.join(cache, k + '.svg')));
if (todo.length) {
  const lib = path.join(path.dirname(require.resolve('mermaid/package.json')), 'dist/mermaid.min.js');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1100, height: 900 } });
  await page.setContent('<meta charset="utf-8"><body style="font-family:\'Noto Sans CJK SC\'"><div id="x"></div></body>');
  await page.addScriptTag({ path: lib });
  await page.evaluate(() => {
    const ink = '#1b2a41', line = '#5b6b82', fill = '#eef2f7';
    const cat = ['#1f4e79', '#c8792b', '#5b8c5a', '#8a5a9e', '#b04a4a', '#4a8fa8', '#8c7a3d', '#6b7280', '#a3b1c6', '#d9b38c', '#a9c4a4', '#c3a9cf'];
    const vars = { fontFamily: '"Noto Sans CJK SC"', fontSize: '15px', primaryColor: fill, primaryBorderColor: line, primaryTextColor: ink,
      lineColor: line, secondaryColor: '#f7f3ea', tertiaryColor: '#ffffff', clusterBkg: '#fafbfc', clusterBorder: '#b8c2d0', edgeLabelBackground: '#ffffff',
      pieStrokeColor: '#ffffff', pieOuterStrokeColor: line, pieOpacity: '1', pieSectionTextColor: '#ffffff', pieTitleTextSize: '17px' };
    vars.xyChart = { backgroundColor: '#ffffff', titleColor: ink, xAxisLabelColor: ink, xAxisTitleColor: ink, xAxisTickColor: line, xAxisLineColor: line,
      yAxisLabelColor: ink, yAxisTitleColor: ink, yAxisTickColor: line, yAxisLineColor: line, plotColorPalette: cat.join(',') };
    cat.forEach((c, i) => { vars['pie' + (i + 1)] = c; });
    mermaid.initialize({ startOnLoad: false, theme: 'base', themeVariables: vars, securityLevel: 'loose', themeCSS: '.nodeLabel p{text-wrap:balance} .grid .tick text{font-size:14px!important} .sectionTitle{font-size:14px!important} .grid path{stroke:none}',
      flowchart: { useMaxWidth: true, htmlLabels: true, wrappingWidth: 190, nodeSpacing: 34, rankSpacing: 40, padding: 10 },
      xyChart: { width: 760, height: 380, titleFontSize: 17 }, gantt: { useMaxWidth: false, useWidth: 1000, fontSize: 13, sectionFontSize: 14, barHeight: 22, barGap: 4, topPadding: 42, leftPadding: 110 } });
  });
  let bad = 0;
  for (const [k, src] of todo) {
    try {
      const draw = (id, s) => page.evaluate(async ([i, x]) => (await mermaid.render('m' + i, x)).svg, [id, s]);
      const fit = (svg) => { const [, w, h] = svg.match(/viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"/); return Math.min(1, 840 / w, 750 / h); };
      let svg = await draw(k, src.replace(/^gantt\n/, 'gantt\n    todayMarker off\n'));
      // A long left-to-right flow prints too small, so use top-to-bottom when that keeps the labels larger.
      if (/^(flowchart|graph)\s+LR/.test(src) && fit(svg) < 0.85) {
        const alt = await draw(k + 't', src.replace(/^(flowchart|graph)\s+LR/, '$1 TB'));
        if (fit(alt) > fit(svg) * 1.1) svg = alt;
      }
      if (fit(svg) < 0.62) console.log(`small labels (${fit(svg).toFixed(2)}): ${src.slice(0, 70).replace(/\n/g, ' ')}`);
      fs.writeFileSync(path.join(cache, k + '.svg'), svg);
    } catch (e) { bad++; console.log('mermaid error ' + k + ': ' + String(e.message).split('\n')[0] + '\n' + src.slice(0, 200)); }
  }
  await browser.close();
  console.log(`rendered ${todo.length - bad} diagrams, ${bad} failed`);
  if (bad) process.exit(1);
}
