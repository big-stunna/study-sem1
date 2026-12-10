// Usage: bun build.mjs <content.mjs> <out.pdf>   (content exports meta, blocks)
import puppeteer from "puppeteer-core";
import { render, PALETTE } from "./lib.mjs";
import { writeFileSync } from "node:fs";
import { execSync } from "node:child_process";
import { pathToFileURL } from "node:url";
import { resolve } from "node:path";

const [, , contentPath, outPath] = process.argv;
const { meta, blocks } = await import(pathToFileURL(resolve(contentPath)).href);
meta.unit = +(/unit(\d)/.exec(contentPath)?.[1] ?? 1);
const ACC = PALETTE[meta.unit].acc;
const browser = await puppeteer.launch({ executablePath: "/usr/bin/brave", headless: "new", args: ["--no-sandbox", "--allow-file-access-from-files"] });

async function pdf(pages) {
  const html = render(meta, blocks, pages);
  const tmp = resolve(outPath + ".html");
  writeFileSync(tmp, html);
  const page = await browser.newPage();
  await page.goto(pathToFileURL(tmp).href, { waitUntil: "networkidle0" });
  await page.evaluateHandle("document.fonts.ready");
  await page.pdf({
    path: outPath, format: "A4", printBackground: true, displayHeaderFooter: true,
    margin: meta.compact ? { top: "16mm", bottom: "16mm", left: "16mm", right: "16mm" } : { top: "20mm", bottom: "20mm", left: "20mm", right: "20mm" },
    headerTemplate: `<div style="font:8px sans-serif;color:${ACC};font-weight:600;width:100%;padding:0 ${meta.compact?16:20}mm;display:flex;justify-content:space-between"><span>${meta.header}</span><span>${meta.eyebrow}</span></div>`,
    footerTemplate: `<div style="font:8px sans-serif;color:#6b6b70;width:100%;padding:0 ${meta.compact?16:20}mm;display:flex;justify-content:space-between"><span>Adani University · Differential Calculus</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`,
  });
  await page.close();
}

// pass 1: no page numbers; locate headings via pdftotext; pass 2: with numbers
await pdf({});
const n = +execSync(`pdfinfo "${outPath}" | awk '/Pages/{print $2}'`).toString();
const pages = {};
const norm = s => s.replace(/\$/g, "").replace(/\s+/g, " ").trim();
for (let i = 1; i <= n; i++) {
  const tx = execSync(`pdftotext -f ${i} -l ${i} "${outPath}" -`).toString();
  for (const m of tx.matchAll(/@@([A-Za-z0-9]+)@@/g)) { const k = m[1].replace(/([a-j])Z/g, (_, c) => c.charCodeAt(0) - 97); if (/^r\d+$/.test(k) && !(k in pages)) pages[k] = i; }
  if (i < 3) continue;                         // skip cover + contents
  const flat = norm(tx);
  for (const mm of tx.matchAll(/^CHAPTER (\d+)$/gm)) { const k = "ch" + mm[1]; if (!(k in pages)) pages[k] = i; }
  if (!("ess" in pages) && /^ESSENTIAL RULES$/m.test(tx)) pages.ess = i;
  if (!("idx" in pages) && /^INDEX$/m.test(tx)) pages.idx = i;
  if (!("key" in pages) && /^ANSWERS$/m.test(tx)) pages.key = i;
  if (!("rev" in pages) && render.revTitle && flat.replace(/[^A-Za-z0-9]/g, "").includes(render.revTitle.replace(/[^A-Za-z0-9]/g, "").slice(0, 16))) pages.rev = i;
}
console.log("located", Object.keys(pages).filter(k => !/^r\d/.test(k)).join(","));
await pdf(pages);
await browser.close();
console.log("built", outPath, n, "pages");
