"""Small toolkit for recording app demo videos.

A host page (host.html) shows a title card, then the app inside a desktop
window or phone frame with captions, then an end card. The page is recorded
with Chrome's screencast, and ffmpeg turns the frames into an MP4 and a GIF.
"""
import asyncio, base64, functools, http.server, os, shutil, subprocess, threading
from pathlib import Path
from playwright.async_api import async_playwright

KIT = Path(__file__).parent
WWW = KIT / "www"
PORT = 8790
SLOW = 2.5  # record in slow motion, then speed up: smoother video on a slow machine


def serve():
    WWW.mkdir(exist_ok=True)
    shutil.copy(KIT / "host.html", WWW / "host.html")
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(WWW))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def link(name, target):
    WWW.mkdir(exist_ok=True)
    p = WWW / name
    if p.is_symlink() or p.exists():
        p.unlink()
    p.symlink_to(target)


class Recorder:
    def __init__(self, page, outdir, quality=85, max_w=1920, max_h=1080):
        self.page, self.outdir, self.frames = page, Path(outdir), []
        self.quality, self.max_w, self.max_h = quality, max_w, max_h

    async def start(self):
        self.cdp = await self.page.context.new_cdp_session(self.page)
        self.cdp.on("Page.screencastFrame", self._on_frame)
        await self.cdp.send("Animation.enable")
        await self.cdp.send("Animation.setPlaybackRate", {"playbackRate": 1 / SLOW})
        await self.page.evaluate(f"window.SLOW = {SLOW}")
        await self.cdp.send("Page.startScreencast", {"format": "jpeg", "quality": self.quality, "everyNthFrame": 1, "maxWidth": self.max_w, "maxHeight": self.max_h})

    def _on_frame(self, ev):
        self.frames.append((ev["metadata"]["timestamp"], ev["data"]))
        asyncio.ensure_future(self.cdp.send("Page.screencastFrameAck", {"sessionId": ev["sessionId"]}))

    async def stop(self):
        await asyncio.sleep(0.3)
        await self.cdp.send("Page.stopScreencast")
        await asyncio.sleep(0.2)

    def write(self, mp4, gif=None, gif_width=800, gif_fps=12):
        d = self.outdir / "frames"
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
        lines = []
        frames = [(ts / SLOW, d) for ts, d in sorted(self.frames)]
        for i, (ts, data) in enumerate(frames):
            f = d / f"{i:05d}.jpg"
            f.write_bytes(base64.b64decode(data))
            dur = (frames[i + 1][0] - ts) if i + 1 < len(frames) else 1.0
            lines.append(f"file '{f}'\nduration {max(dur, 0.001):.4f}")
        lines.append(f"file '{d / f'{len(frames) - 1:05d}.jpg'}'")
        lst = self.outdir / "frames.txt"
        lst.write_text("\n".join(lines))
        tmp = str(mp4).replace(".mp4", ".tmp.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                        "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                        "-movflags", "+faststart", tmp], check=True)
        os.replace(tmp, mp4)
        if gif:
            pal = self.outdir / "palette.png"
            vf = f"fps={gif_fps},scale={gif_width}:-1:flags=lanczos"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-vf", vf + ",palettegen=stats_mode=diff", str(pal)], check=True)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-i", str(pal), "-lavfi",
                            vf + " [x]; [x][1:v] paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle", str(gif)], check=True)
        return len(frames)


FAKE_DATE = """(() => { if (!location.pathname.startsWith('%s')) return;
  const T = new Date('%s').getTime(), O = Date, S = O.now();
  class D extends O { constructor(...a) { super(...(a.length ? a : [T + (O.now() - S)])); } static now() { return T + (O.now() - S); } }
  window.Date = D; })();"""


async def open_host(p, fake_date=None):
    browser = await p.chromium.launch(args=["--force-color-profile=srgb", "--font-render-hinting=none"])
    ctx = await browser.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    if fake_date:
        await ctx.add_init_script(FAKE_DATE % fake_date)
    page = await ctx.new_page()
    await page.goto(f"http://127.0.0.1:{PORT}/host.html")
    return browser, page


def app_frame(page):
    return page.frame_locator("#app")


def pause(s):
    return asyncio.sleep(s * SLOW)


async def inner(page):
    """The app iframe as a Frame object, for evaluate() and scrolling."""
    h = await page.query_selector("#app")
    return await h.content_frame()


async def smooth_scroll(frame, y, wait=1.0, dur=0.8):
    ms = dur * 1000 * SLOW
    await frame.evaluate("""([y, ms]) => { const s = scrollY, max = document.documentElement.scrollHeight - innerHeight;
      const to = Math.max(0, Math.min(y, max)), t0 = performance.now();
      const ease = (t) => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
      const step = () => { const t = Math.min(1, (performance.now() - t0) / ms); scrollTo(0, s + (to - s) * ease(t)); if (t < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step); }""", [y, ms])
    await asyncio.sleep(max(wait, dur) * SLOW)


async def type_slow(locator, text, delay=110):
    await locator.click()
    await locator.press_sequentially(text, delay=delay * SLOW)


async def scroll_el(frame, selector, y, dur=0.9, wait=None):
    """Smoothly scroll a scrollable element inside the app. y='end' scrolls to the bottom."""
    ms = dur * 1000 * SLOW
    await frame.evaluate("""([sel, y, ms]) => { const el = document.querySelector(sel); if (!el) return;
      const s = el.scrollTop, max = el.scrollHeight - el.clientHeight, to = y === 'end' ? max : Math.max(0, Math.min(y, max)), t0 = performance.now();
      const ease = (t) => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
      const step = () => { const t = Math.min(1, (performance.now() - t0) / ms); el.scrollTop = s + (to - s) * ease(t); if (t < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step); }""", [selector, y, ms])
    await asyncio.sleep((wait if wait is not None else dur) * SLOW)
