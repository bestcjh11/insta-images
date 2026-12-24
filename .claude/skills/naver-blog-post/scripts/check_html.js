// 복사 버튼이 모두 작동하는지 확인.  node check_html.js /절대경로/page.html [미리보기.png]
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 700, height: 900 } });
  await c.grantPermissions(['clipboard-read', 'clipboard-write']);
  const p = await c.newPage(); await p.goto('file://' + process.argv[2]); await p.waitForTimeout(3000);
  const btn = p.locator('button'), n = await btn.count(); let bad = 0;
  for (let i = 0; i < n; i++) {
    const img = await btn.nth(i).evaluate(e => !e.dataset.t);
    await btn.nth(i).click(); await p.waitForTimeout(1200);
    const type = await p.evaluate(async () => (await navigator.clipboard.read())[0].types.join());
    const ok = (await btn.nth(i).textContent()).startsWith('복사됨') && type === (img ? 'image/png' : 'text/plain');
    if (!ok) { bad++; console.log('실패', i + 1, type); }
  }
  console.log(`버튼 ${n}개 중 ${n - bad}개 정상`);
  if (process.argv[3]) { await p.waitForTimeout(3100); await p.screenshot({ path: process.argv[3], fullPage: true }); }
  await b.close(); process.exit(bad ? 1 : 0);
})();
