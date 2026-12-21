import { test, expect } from "@playwright/test";

test("two Ukrainian output paths are visible as first-class modes", async ({ page }) => {
  await page.goto("/");
  const modes = page.getByRole("group", { name: "Режим української передачі" });
  await expect(modes).toBeVisible();
  await expect(page.locator("#mode-phonetic")).toHaveAttribute("aria-pressed", "true");
  await expect(page.locator("#mode-romanization")).toHaveAttribute("aria-pressed", "false");
});

test("phonetic mode keeps IPA and Ukrainian IPA-adapted output together", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ကာ");
  await expect(page.locator("#ua-panel")).toBeVisible();
  await expect(page.locator("#ipa-panel")).toBeVisible();
  await expect(page.locator("#romanization-panel")).toBeVisible();
  await expect(page.locator("#ua-romanization-panel")).toBeHidden();
  await expect(page.locator("#uk")).toContainText("???");
});

test("romanization mode presents its own Ukrainian result while preserving raw IPA and MLCTS diagnostics", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ကာ");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#ua-romanization-panel")).toBeVisible();
  await expect(page.locator("#ua-panel")).toBeHidden();
  await expect(page.locator("#ipa-panel")).toBeVisible();
  await expect(page.locator("#romanization-panel")).toBeVisible();
  await expect(page.locator("#ua-romanization-result")).not.toBeEmpty();
  await expect(page.locator("#ua-romanization-status")).toContainText(/PROPOSED|PARTIAL|UNSUPPORTED|PASSTHROUGH/);
});

test("switching back to phonetic mode does not overwrite the romanization result", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ကာ");
  await page.locator("#mode-romanization").click();
  const romanized = await page.locator("#ua-romanization-result").textContent();
  await page.locator("#mode-phonetic").click();
  await expect(page.locator("#ua-panel")).toBeVisible();
  await expect(page.locator("#ipa-panel")).toBeVisible();
  await expect(page.locator("#romanization-panel")).toBeVisible();
  await expect(page.locator("#ua-romanization-panel")).toBeHidden();
  await expect(page.locator("#ua-romanization-result")).toHaveText(romanized || "");
});
