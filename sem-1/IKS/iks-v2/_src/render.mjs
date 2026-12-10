import { chromium } from '/home/sleepy/.local/share/mise/installs/node/26.5.0/lib/node_modules/omniroute/node_modules/playwright-core/index.mjs';
const b = await chromium.launch({ executablePath: '/usr/bin/brave' });
const p = await b.newPage();
await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle' });
const label = process.argv[4] || 'Indian Knowledge System';
await p.pdf({ path: process.argv[3], format: 'A4', printBackground: true, displayHeaderFooter: true,
  margin: { top: '18mm', bottom: '17mm', left: '18mm', right: '18mm' },
  headerTemplate: `<div style="font-family:Liberation Serif,serif;font-size:7.5pt;color:#7a6a5c;width:100%;padding:0 18mm;letter-spacing:.5px;border-bottom:.5pt solid #3b2a1f;text-transform:uppercase">${label}</div>`,
  footerTemplate: '<div style="font-family:Liberation Serif,serif;font-size:7.5pt;color:#7a6a5c;width:100%;padding:0 18mm;display:flex;justify-content:space-between"><span>IKS · End-sem revision</span><span>Page <span class="pageNumber"></span></span></div>' });
await b.close();
