import { test, expect } from '@playwright/test';

test('has title', async ({ page }) => {
  await page.goto('http://localhost:3000/');

  // Expect a title "to contain" a substring.
  await expect(page).toHaveTitle(/News \+ Finance Analytics/);
});

test('should navigate to the news feed', async ({ page }) => {
  await page.goto('http://localhost:3000/');
  await page.click('text=News Feed');
  await expect(page).toHaveURL('http://localhost:3000/news');
  await expect(page.locator('h1')).toContainText('News Feed');
});
