import asyncio, sys
sys.path.insert(0, '/home/claude/demo-kit')
import kit, fpl_mock
from kit import pause
from playwright.async_api import async_playwright

OUT = kit.KIT / 'out' / 'fpl'
CAP = "demo.caption({!r}, {!r})"

async def main():
    OUT.mkdir(parents=True, exist_ok=True)
    kit.serve()
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--force-color-profile=srgb"])
        ctx = await browser.new_context(viewport={"width": 1920, "height": 1080}, service_workers='block')
        await ctx.add_init_script("(() => { if (location.hostname !== 'fpl.local') return; const T = new Date('2026-12-10T12:00:00Z').getTime(), O = Date, S = O.now(); class D extends O { constructor(...a) { super(...(a.length ? a : [T + (O.now() - S)])); } static now() { return T + (O.now() - S); } } window.Date = D; })();")
        await fpl_mock.install(ctx, kit.KIT / 'fpl-dist')
        page = await ctx.new_page()
        await page.goto(f"http://127.0.0.1:{kit.PORT}/host.html")
        await page.evaluate("demo.card({kicker:'Fantasy Premier League', title:'FPL Advisor', subtitle:'Arrives with the decision already made, before every deadline.'})")
        await page.evaluate("demo.setup({mode:'phone', src:'http://fpl.local/', w:390, h:844, scale:1.15, a1:'#123a4a', a2:'#3a2430', brand:'FPL Advisor'})")
        app = kit.app_frame(page)
        await app.get_by_text('Commit').first.wait_for(timeout=15000)
        fr = page.frames[1]
        rec = kit.Recorder(page, OUT); await rec.start()
        await pause(2.8)
        await page.evaluate("demo.stage()")
        await page.evaluate(CAP.format('Opens on the answer.', 'This week’s transfer, captain and vice-captain, with a deadline countdown.'))
        await pause(3.0)
        await page.evaluate(CAP.format('Your squad, with fitness flags.', 'Rebuilt from live FPL data every night.'))
        await kit.smooth_scroll(fr, 640, 2.6, dur=1.3)
        await page.evaluate(CAP.format('Honest about its own accuracy.', 'Prediction error tracked every gameweek, next to your mini-league race.'))
        await kit.smooth_scroll(fr, 1300, 2.8, dur=1.3)
        await kit.smooth_scroll(fr, 0, 1.0, dur=0.9)
        await app.get_by_text('Why this', exact=True).click(); await pause(0.8)
        await page.evaluate(CAP.format('Every pick explains itself.', 'Expected points, captain confidence and the plans it turned down.'))
        await pause(2.2)
        await kit.smooth_scroll(fr, 520, 1.8, dur=1.2)
        btn = app.get_by_text('See the numbers').first
        await btn.click(); await pause(0.6)
        await page.evaluate(CAP.format('Down to each player’s numbers.', 'Goals, assists, clean sheets and the model’s strongest drivers.'))
        await kit.smooth_scroll(fr, 700, 2.8, dur=1.2)
        await kit.smooth_scroll(fr, 0, 0.9, dur=0.8)
        await app.locator('nav').get_by_text('Chips', exact=True).click(); await pause(0.6)
        await page.evaluate(CAP.format('Plans the chips ahead.', 'When to play Bench Boost and Triple Captain, and what they are worth.'))
        await pause(2.8)
        await app.locator('nav').get_by_text('Record', exact=True).click(); await pause(0.6)
        await page.evaluate(CAP.format('Every decision on the record.', 'What was recommended, what was committed, and every override.'))
        await pause(2.8)
        await page.evaluate("demo.card({kicker:'Personal app · sample data shown', title:'FPL Advisor', subtitle:'Built by Keshav Peri with an overnight team of AI agents.', url:'github.com/KeshavPeri/fpl-advisor'})")
        await pause(3.4)
        await rec.stop()
        print('frames', rec.write(OUT / 'fpl-advisor-demo.mp4', OUT / 'fpl-advisor-demo.gif'))
        await browser.close()

asyncio.run(main())
