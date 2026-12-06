// playwright-check.mjs — Playwright visual check for AI agents (Node)
// Usage: node examples/playwright-check.mjs http://localhost:8000/page.html
// Output: screenshots/ + console report. Exit 1 on any failure.
import { chromium } from "@playwright/test";
import { mkdirSync } from "node:fs";

const url = process.argv[2] || "http://localhost:8000/examples/trang-gioi-thieu.html";
mkdirSync("screenshots", { recursive: true });

const sizes = [
  { name: "desktop-1440", width: 1440, height: 900 },
  { name: "mobile-390", width: 390, height: 844 },
];

let failures = 0;
const browser = await chromium.launch();

for (const size of sizes) {
  const page = await browser.newPage({ viewport: size });
  const errors = [];
  page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });
  page.on("pageerror", (e) => errors.push(String(e)));
  page.on("requestfailed", (r) => errors.push("REQ FAILED: " + r.url()));

  await page.goto(url, { waitUntil: "networkidle" });
  await page.waitForTimeout(800);
  await page.screenshot({ path: `screenshots/${size.name}.png`, fullPage: true });

  const overflow = await page.evaluate(
    () => document.documentElement.scrollWidth > document.documentElement.clientWidth
  );
  const clipped = await page.evaluate(() =>
    [...document.querySelectorAll("*")]
      .filter((el) => el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).overflowX === "hidden")
      .slice(0, 5)
      .map((el) => el.tagName + "." + (el.className || "") + " :: " + el.textContent.slice(0, 40))
  );

  console.log(`\n[${size.name}] ${size.width}x${size.height}`);
  console.log(`  console errors: ${errors.length}`);
  errors.forEach((e) => console.log("    ! " + e));
  console.log(`  horizontal overflow: ${overflow}`);
  console.log(`  clipped elements: ${clipped.length}`);
  clipped.forEach((c) => console.log("    ! " + c));

  if (errors.length || overflow) failures++;
  await page.close();
}

await browser.close();
console.log(failures ? `\nFAIL: ${failures} size(s) failed. View screenshots/ and fix.` : "\nPASS: all sizes clean. View screenshots/ to confirm visually.");
process.exit(failures ? 1 : 0);
