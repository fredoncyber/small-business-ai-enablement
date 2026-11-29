const { test, expect } = require('@playwright/test');
const customerCopy = '[data-copy="customerOutput"]';
const opsCopy = '[data-copy="opsOutput"]';
async function buildCustomer(page) {
  await page.locator('#sampleCustomer').click();
  await page.locator('#customer').getByRole('button', { name: 'Build prompt' }).click();
}
async function buildOperations(page) {
  await page.locator('#sampleOps').click();
  await page.locator('#operations').getByRole('button', { name: 'Build prompt' }).click();
}
async function calculate(page) {
  await page.getByRole('button', { name: 'Calculate estimated impact' }).click();
}
test.beforeEach(async ({ page }) => {
  await page.goto('/');
});
test('customer workflow and stale prompt invalidation', async ({ page }) => {
  await expect(page.locator(customerCopy)).toBeDisabled();
  await buildCustomer(page);
  await expect(page.locator('#customerOutput')).toHaveValue(/Saturday hours and prices unknown/);
  await expect(page.locator('#customerOutput')).toHaveValue(/Do not ask for payment details/);
  await expect(page.locator(customerCopy)).toBeEnabled();
  await page.locator('#question').fill('Different question');
  await expect(page.locator('#customerOutput')).toHaveValue('');
  await expect(page.locator(customerCopy)).toBeDisabled();
  await expect(page.locator('#customerCopyStatus')).toBeEmpty();
});
test('operations and isolated form clearing', async ({ page }) => {
  await buildCustomer(page);
  await buildOperations(page);
  await expect(page.locator('#opsOutput')).toHaveValue(/mark missing details TBD/);
  await expect(page.locator('#opsOutput')).toHaveValue(/coordinator review/);
  await page.locator('#resetOps').click();
  await expect(page.locator('#notes')).toHaveValue('');
  await expect(page.locator('#opsOutput')).toHaveValue('');
  await expect(page.locator(opsCopy)).toBeDisabled();
  await expect(page.locator(customerCopy)).toBeEnabled();
  await expect(page.locator('#customerOutput')).not.toHaveValue('');
  await page.locator('#resetCustomer').click();
  await expect(page.locator('#question')).toHaveValue('');
  await expect(page.locator('#facts')).toHaveValue('');
});
test('calculator positive negative zero and reset', async ({ page }) => {
  await calculate(page);
  await expect(page.locator('#results dd')).toHaveText(['15','50%','5','$125.00','$105.00']);
  await page.locator('#after').fill('40');
  await expect(page.locator('#results')).toBeEmpty();
  await calculate(page);
  await expect(page.locator('#results dd')).toHaveText(['-10','-33.33%','-3.33','-$83.33','-$103.33']);
  await page.locator('#before').fill('0');
  await calculate(page);
  await expect(page.locator('#results dd').nth(1)).toHaveText('N/A');
  await page.locator('#clearMetrics').click();
  await expect(page.locator('#before')).toHaveValue('');
  await expect(page.locator('#results')).toBeEmpty();
  await page.locator('#resetMetrics').click();
  await calculate(page);
  await expect(page.locator('#results dd').last()).toHaveText('$105.00');
});
test('invalid inputs rejected', async ({ page }) => {
  await page.locator('#question').fill('   ');
  await page.locator('#facts').fill('Known facts');
  await page.locator('#customer').getByRole('button',{name:'Build prompt'}).click();
  await expect(page.locator('#customerError')).not.toBeEmpty();
  await expect(page.locator(customerCopy)).toBeDisabled();
  await page.locator('#before').fill('-1');
  await calculate(page);
  expect(await page.locator('#before').evaluate(el=>el.validity.rangeUnderflow)).toBe(true);
  await expect(page.locator('#results')).toBeEmpty();
  await page.locator('#before').fill('30');
  await page.locator('#frequency').fill('1.5');
  await calculate(page);
  expect(await page.locator('#frequency').evaluate(el=>el.validity.stepMismatch)).toBe(true);
});
test('clipboard success and independent status using controlled browser API stub', async ({ page }) => {
  await page.evaluate(() => {
    Object.defineProperty(navigator, 'clipboard', { configurable: true, value: {
      writeText: async text => { window.__testCopied = text; }
    }});
  });
  await buildCustomer(page);
  await buildOperations(page);
  await page.locator(customerCopy).click();
  await expect(page.locator('#customerCopyStatus')).toHaveText('Copied. Review before pasting.');
  expect(await page.evaluate(()=>window.__testCopied)).toContain('Can I pick up Saturday?');
  await page.locator(opsCopy).click();
  await expect(page.locator('#opsCopyStatus')).toHaveText('Copied. Review before pasting.');
  await expect(page.locator('#customerCopyStatus')).toHaveText('Copied. Review before pasting.');
  await page.locator('#question').fill('Changed');
  await expect(page.locator('#customerCopyStatus')).toBeEmpty();
  await expect(page.locator('#opsCopyStatus')).not.toBeEmpty();
});
test('clipboard denial fallback and stale asynchronous completion', async ({ page }) => {
  await page.evaluate(() => {
    Object.defineProperty(navigator, 'clipboard', { configurable: true, value: {
      writeText: async () => { throw new Error('Denied'); }
    }});
  });
  await buildCustomer(page);
  await page.locator(customerCopy).click();
  await expect(page.locator('#customerCopyStatus')).toHaveText('Copy manually with your keyboard.');
  await expect(page.locator('#customerOutput')).toBeFocused();
  await page.evaluate(() => {
    navigator.clipboard.writeText = () => new Promise(resolve => { window.__finishCopy = resolve; });
  });
  await page.locator(customerCopy).click();
  await expect.poll(()=>page.evaluate(()=>typeof window.__finishCopy)).toBe('function');
  await page.locator('#question').fill('New question');
  await page.evaluate(async()=>{window.__finishCopy(); await Promise.resolve();});
  await expect(page.locator('#customerCopyStatus')).toBeEmpty();
  await expect(page.locator(customerCopy)).toBeDisabled();
});
test('clear all and restore calculator example', async ({ page }) => {
  await buildCustomer(page);
  await buildOperations(page);
  await calculate(page);
  await page.locator('#clearAll').click();
  for(const id of ['question','facts','notes','customerOutput','opsOutput','before','after','frequency','rate','cost'])
    await expect(page.locator('#'+id)).toHaveValue('');
  await expect(page.locator('#results')).toBeEmpty();
  await expect(page.locator('#status')).toContainText('clipboard is not cleared');
  await expect(page.locator(customerCopy)).toBeDisabled();
  await expect(page.locator(opsCopy)).toBeDisabled();
  await page.locator('#resetMetrics').click();
  await calculate(page);
  await expect(page.locator('#results dd').last()).toHaveText('$105.00');
});
test('portfolio navigation and local assets', async ({ page }) => {
  await page.getByRole('link',{name:'Professional portfolio and implementation evidence'}).click();
  await expect(page).toHaveURL(/portfolio\.html$/);
  await expect(page.getByRole('heading',{level:1})).toContainText('Practical AI');
  await page.getByRole('link',{name:'Try operations'}).click();
  await expect(page).toHaveURL(/index\.html#operations$/);
  await expect(page.locator('#operations')).toBeVisible();
  await buildOperations(page);
  await expect(page.locator('#opsOutput')).not.toHaveValue('');
});
test('no application network requests or script errors during workflows', async ({page})=>{
  const requests=[], errors=[];
  page.on('request',r=>requests.push(r.url()));
  page.on('pageerror',e=>errors.push(e.message));
  await buildCustomer(page);
  await buildOperations(page);
  await calculate(page);
  await page.locator('#clearAll').click();
  expect(requests).toEqual([]);
  expect(errors).toEqual([]);
});
test('layout fits viewport', async ({page})=>{
  for(const path of ['/','/portfolio.html']){
    await page.goto(path);
    expect(await page.evaluate(()=>document.documentElement.scrollWidth <= window.innerWidth + 1)).toBe(true);
  }
});
