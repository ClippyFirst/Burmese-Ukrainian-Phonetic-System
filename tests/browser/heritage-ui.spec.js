import { test, expect } from "@playwright/test";

test("heritage-led service keeps the converter as the primary task", async ({ page }) => {
  await page.goto("/");
  await expect(page.locator(".brand")).toBeVisible();
  await expect(page.locator("h1")).toContainText("Бірманський текст");
  await expect(page.locator("#source")).toBeVisible();
  await expect(page.locator("#source")).toHaveAttribute("lang", "my");
  await expect(page.locator(".local")).toContainText("браузері");
  await expect(page.locator("#research-details")).not.toHaveAttribute("open");
  await expect(page.locator(".research-notice")).not.toHaveAttribute("open");
});

test("quick results preserve Ukrainian, IPA and MLCTS as distinct layers", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ကာ");
  await expect(page.locator("#results")).toBeVisible();
  await expect(page.locator("#ua-panel")).toBeVisible();
  await expect(page.locator("#ipa-panel")).toBeVisible();
  await expect(page.locator("#romanization-panel")).toBeVisible();
  await expect(page.locator("#ua-panel")).toContainText("Практична українська передача");
  await expect(page.locator("#ipa-panel")).toContainText("Фонетичний запис");
  await expect(page.locator("#romanization-panel")).toContainText("Романізація");
  await expect(page.locator("#research-details")).not.toHaveAttribute("open");
});

test("mobile service has no page-level horizontal overflow", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/");
  await expect(page.locator("#source")).toBeVisible();
  await expect(page.locator("#example")).toBeVisible();
  const dimensions = await page.evaluate(() => ({
    viewport: document.documentElement.clientWidth,
    content: document.documentElement.scrollWidth
  }));
  expect(dimensions.content).toBeLessThanOrEqual(dimensions.viewport);
  const buttonHeight = await page.locator("#example").evaluate(element => element.getBoundingClientRect().height);
  expect(buttonHeight).toBeGreaterThanOrEqual(44);
});

test("methodology page shares the heritage design tokens and retains document content", async ({ page }) => {
  await page.goto("/system.html");
  await expect(page.locator("h1")).toContainText("бірманська вимова");
  await expect(page.locator(".document")).toBeVisible();
  const paper = await page.locator("body").evaluate(element => getComputedStyle(element).backgroundColor);
  expect(paper).not.toBe("rgba(0, 0, 0, 0)");
  await expect(page.getByRole("link", { name: "Сервіс", exact: true })).toBeVisible();
});


test("legacy methodology page keeps pipeline evidence while using the heritage palette", async ({ page }) => {
  await page.goto("/methodology.html");
  await expect(page.locator("main.page")).toBeVisible();
  await expect(page.locator("h1")).toBeVisible();
  await expect(page.locator("#s3")).toContainText("фонемний кандидат");
  await expect(page.locator("#s8")).toContainText("Google Burmese WFST");
  const accent = await page.locator("html").evaluate(element =>
    getComputedStyle(element).getPropertyValue("--accent").trim()
  );
  expect(accent).toBe("#982c36");
});

test("compact mobile viewport keeps the service within the screen width", async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 720 });
  await page.goto("/");
  await expect(page.locator("#source")).toBeVisible();
  const dimensions = await page.evaluate(() => ({
    viewport: document.documentElement.clientWidth,
    content: document.documentElement.scrollWidth
  }));
  expect(dimensions.content).toBeLessThanOrEqual(dimensions.viewport);
  await expect(page.locator("#example")).toHaveCSS("min-height", "44px");
});
