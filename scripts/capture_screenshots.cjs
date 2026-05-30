const path = require("path");
const { chromium } = require("../../CRM-Audience-Segmentation-QA-Console/node_modules/playwright");

const root = path.resolve(__dirname, "..");
const baseUrl = process.env.APP_URL || "http://localhost:4193";
const imageDir = path.join(root, "docs", "images");

async function capture(page, view, fileName) {
  await page.click(`[data-view="${view}"]`);
  await page.waitForTimeout(250);
  await page.screenshot({
    path: path.join(imageDir, fileName),
    fullPage: true,
  });
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  await page.goto(baseUrl, { waitUntil: "networkidle" });
  await capture(page, "discovery", "workflow-discovery-map.png");
  await capture(page, "requirements", "requirements-repository.png");
  await capture(page, "readiness", "data-ai-readiness.png");
  await capture(page, "adoption", "adoption-feedback-loop.png");
  await browser.close();
  console.log("Captured XMOS portfolio artifact screenshots.");
})().catch((error) => {
  console.error(error);
  process.exit(1);
});
