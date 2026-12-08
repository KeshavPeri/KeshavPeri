import asyncio, sys
sys.path.insert(0, '/home/claude/demo-kit')
import jerry_mock
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width': 1440, 'height': 900})
        await jerry_mock.install(ctx, '/home/claude/demo-kit/jerry-dist')
        pg = await ctx.new_page()
        await pg.goto('https://jerry.local/the-jerry-predictions/'); await pg.wait_for_timeout(1500)
        await pg.locator('button', has_text='Keshav').first.click(); await pg.wait_for_timeout(1200)
        await pg.screenshot(path='out/jerry-table.png')
        await pg.get_by_role('tab', name='Premier League questions').or_(pg.locator('button', has_text='Premier League questions')).first.click(); await pg.wait_for_timeout(800)
        await pg.screenshot(path='out/jerry-questions.png')
        await ctx.close()
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        await jerry_mock.install(ctx, '/home/claude/demo-kit/jerry-dist')
        pg = await ctx.new_page()
        await pg.goto('https://jerry.local/the-jerry-predictions/'); await pg.wait_for_timeout(1500)
        await pg.locator('button', has_text='Keshav').first.click(); await pg.wait_for_timeout(1000)
        await pg.locator('button', has_text='Cups').first.click(); await pg.wait_for_timeout(800)
        await pg.screenshot(path='out/jerry-cups-m.png')
        await b.close()
asyncio.run(main())
