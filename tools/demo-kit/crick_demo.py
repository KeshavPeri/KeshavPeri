import asyncio, sys
sys.path.insert(0, '/home/claude/demo-kit')
import kit
from kit import pause
from playwright.async_api import async_playwright

OUT = kit.KIT / 'out' / 'crickllion'
CAP = "demo.caption({!r}, {!r})"

async def answer(page, app, text, wait=1.6):
    await kit.type_slow(app.locator('#guess'), text, delay=80)
    await pause(0.25)
    await app.locator('#guess').press('Enter')
    await pause(wait)

async def main():
    OUT.mkdir(parents=True, exist_ok=True)
    kit.link('crick', '/home/claude/crickllion/site')
    kit.serve()
    async with async_playwright() as p:
        browser, page = await kit.open_host(p, fake_date=('/crick', '2026-11-28T10:00:00Z'))
        await page.evaluate("demo.card({kicker:'A daily cricket quiz', title:'Crickllion', subtitle:'Six balls, one over a day. How deep is your cricket knowledge?'})")
        await page.evaluate("demo.setup({mode:'desk', src:'/crick/', w:1440, h:900, scale:0.85, a1:'#1f5a3a', a2:'#1d4a5c', addr:'keshavperi.github.io/crickllion'})")
        await pause(1.2)
        app = kit.app_frame(page)
        rec = kit.Recorder(page, OUT); await rec.start()
        await pause(2.8)
        await page.evaluate("demo.stage()")
        await page.evaluate(CAP.format('Everyone bowls the same over each day', ''))
        await pause(2.2)
        await app.locator('[data-action="start"]').click(); await pause(0.8)
        await page.evaluate(CAP.format('Rarer answers score more runs', ''))
        await answer(page, app, 'Sri Lanka', 2.2)
        await app.locator('[data-action="next"]').click(); await pause(0.8)
        await page.evaluate(CAP.format('Wrong? Try again before the clock runs out', ''))
        await answer(page, app, 'Virat Kohli', 1.3)
        await app.locator('#guess').fill('')
        await answer(page, app, 'Karun Nair', 2.0)
        await app.locator('[data-action="next"]').click(); await pause(0.6)
        await page.evaluate(CAP.format('Six balls, up to 36 runs', ''))
        for name in ['Chaminda Vaas', 'Devdutt Padikkal', 'Karan Sharma']:
            await answer(page, app, name, 1.0)
            await app.locator('[data-action="next"]').click(); await pause(0.5)
        await answer(page, app, 'Tom Blundell', 1.2)
        nxt = app.locator('[data-action="next"]')
        if await nxt.count():
            await nxt.click(); await pause(1.0)
        await page.evaluate(CAP.format('Every answer comes with its source', ''))
        fr = await kit.inner(page)
        await pause(2.6)
        await page.evaluate("demo.card({kicker:'Free, no accounts, no ads', title:'Crickllion', subtitle:'Questions built from public Cricsheet scorecards. Made by Keshav Peri with AI agents.', url:'github.com/KeshavPeri/crickllion'})")
        await pause(3.4)
        await rec.stop()
        print('frames', rec.write(OUT / 'crickllion-demo.mp4', OUT / 'crickllion-demo.gif'))
        await browser.close()

asyncio.run(main())
