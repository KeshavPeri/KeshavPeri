import asyncio, sys
sys.path.insert(0, '/home/claude/demo-kit')
import kit
from kit import pause
from playwright.async_api import async_playwright

OUT = kit.KIT / 'out' / 'tickle'

async def main():
    OUT.mkdir(parents=True, exist_ok=True)
    kit.link('tickle', '/home/claude/tickle')
    kit.serve()
    async with async_playwright() as p:
        browser, page = await kit.open_host(p, fake_date=('/tickle', '2026-11-15T12:00:00Z'))
        await page.evaluate("demo.card({kicker:'A daily stock guessing game', title:'TICKle', subtitle:'Guess the mystery stock from its price chart and a few clues.'})")
        await page.evaluate("demo.setup({mode:'phone', src:'/tickle/', w:390, h:844, scale:1.15, a1:'#1d3b2f', a2:'#14304a', brand:'TICKle'})")
        await pause(1.2)
        rec = kit.Recorder(page, OUT); await rec.start()
        await pause(2.8)
        app = kit.app_frame(page); fr = await kit.inner(page)
        await page.evaluate("demo.stage()")
        await page.evaluate("demo.caption('One mystery stock a day.', 'Everyone gets the same chart and six guesses.')")
        await pause(2.0)
        for tf in ['1Y', '1M', '6M']:
            await app.locator(f'.seg button:text-is("{tf}")').click(); await pause(0.7)
        await page.evaluate("demo.caption('Every guess returns clues.', 'Sector, industry, price, one-year return and dividend, each marked close or far.')")
        await kit.type_slow(app.locator('#search'), 'NVDA'); await pause(0.3)
        await app.locator('#guessBtn').click(); await pause(0.6)
        await kit.smooth_scroll(fr, 380, 2.2)
        await kit.smooth_scroll(fr, 0, 0.9)
        await page.evaluate("demo.caption('Same sector. Getting warmer.', 'Green means a match. Amber means close.')")
        await kit.type_slow(app.locator('#search'), 'AMZN'); await pause(0.3)
        await app.locator('#guessBtn').click(); await pause(0.6)
        await kit.smooth_scroll(fr, 380, 2.4)
        await page.evaluate("demo.caption('Stuck? Take a hint.', 'Reveal the industry or a blurred logo.')")
        await kit.smooth_scroll(fr, 560, 1.0)
        await app.locator('#hintIndustry').click(); await pause(1.8)
        await kit.smooth_scroll(fr, 0, 0.9)
        await page.evaluate("demo.caption('Solved in three.', 'Then share your result without spoiling it.')")
        await kit.type_slow(app.locator('#search'), 'TSLA'); await pause(0.3)
        await app.locator('#guessBtn').click(); await pause(1.6)
        h = await fr.evaluate("document.body.scrollHeight")
        await kit.smooth_scroll(fr, h, 2.8)
        await page.evaluate("demo.card({kicker:'Played every day by two people', title:'TICKle', subtitle:'Free, no sign-up. Built by Keshav Peri with Claude Code.', url:'github.com/KeshavPeri/tickle'})")
        await pause(3.2)
        await rec.stop()
        n = rec.write(OUT / 'tickle-demo.mp4', OUT / 'tickle-demo.gif')
        print('frames', n)
        await browser.close()

asyncio.run(main())
