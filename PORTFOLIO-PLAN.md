# GitHub portfolio plan

Owner: Keshav Peri (github.com/KeshavPeri). Started 8 Dec 2026 with Claude. Any agent (Claude, ChatGPT Codex) can pick this up: read this file top to bottom, do the first unticked task, tick it, commit, repeat.

## The goal

A recruiter or hiring manager who opens github.com/KeshavPeri should understand in under a minute what Keshav builds, who uses it, and how he uses AI to build it. Keshav targets non-coding AI roles (forward-deployed, AI deployment, AI product), so the story matters more than the code: real problem, shipped product, real users, AI-driven build process.

## Rules for whoever works on this

1. **Never break a running app.** Only add or change README files and files under `docs/media/` (plus the profile repo). Do not touch app code, workflows, data, `.env` files or secrets.
2. **Respect each repo's own rules.** `fpl-advisor` and `the-jerry-predictions` forbid commits to `main`: push a branch and leave a pull request for Keshav to merge (see "Branches" below). The other repos accept README commits to `main`.
3. **Plain English, no hype.** Short sentences, no "revolutionary", "seamless", "leverage", "cutting-edge". Write like a competent colleague. Every claim must be true; if unsure, leave it out.
4. **Real numbers only.** Usage claims come from this file's "Facts" section, which came from Keshav. Do not invent users, metrics or stars.
5. **No private data.** No real names other than Keshav's and the credited co-founder, no emails, keys, Supabase URLs, phone numbers or personal financial details in any README or video.
6. **Credit people.** Inflo's mockups and design system are by co-founder Devasri; say so.
7. **Free only.** No paid tools or services.
8. **After each task:** tick it here, add one line to the Log at the bottom, commit with a clear message.

## Facts (from Keshav, safe to state)

- FPL Advisor: Keshav uses it every day. Live: https://fpl-advisor-wine.vercel.app
- Tickle: two people play it every day.
- The Jerry Predictions: used by Keshav and three friends for the 2026/27 season.
- Inflo: prototype stage. B2B deal operating system for India's creator economy. Keshav is technical co-founder; Devasri owns product and design.
- Glass Pomodoro: free web app + Mac app, released 8 Dec 2026. Live: https://keshavperi.github.io/glass-pomodoro/
- All apps were built by Keshav working with AI agents (Claude Code, Codex). He describes himself as a non-professional coder who designs the systems and agents that write the code.
- App Factory (Claude) and Codex App Factory: his own semi-autonomous build pipelines. Overnight agents (analyst/product manager, builder, QA) turn GitHub issues into draft pull requests; Keshav reviews from his phone and merges by hand.

## Featured projects, in order

| # | Repo | Video? | How to capture |
|---|---|---|---|
| 1 | fpl-advisor | Yes, 20-30 s | Built locally against sample data (`tools/demo-kit/fpl_mock.py` stands in for Supabase). Never film the live site: it shows real people's names. |
| 2 | biz (Inflo) | Yes, 20-30 s | Local: open `docs/mockups/inflo-one.html` and the other mockups in a headless browser and record. |
| 3 | crickllion | Yes, 20-30 s | Local: `npm run build && npm start`, record a played over. |
| 4 | tickle | Yes, 20-30 s | Local: `python3 -m http.server 8080` from the repo root, record a game. |
| 5 | the-jerry-predictions | Screenshots | Live GitHub Pages site (needs Supabase). |
| 6 | glass-pomodoro | Screenshot exists | Already has README and screenshot. Add a short GIF later if time allows. |
| 7 | app-factory + codex-app-factory | Diagram, no video | One clear "how my AI build pipeline works" diagram (SVG/PNG). |

`job-sniper` and `Bali-Bingo` are private and stay out.

## Media standard

- Videos: MP4, H.264, 1280x720 (desktop apps) or a phone-frame layout centred in 1280x720 (mobile-first apps), 30 fps, silent, 20-30 s. Structure: 2 s title card (name + one line) → 3-5 short scenes, each with a one-line caption → 2 s end card with the live link.
- README preview: an animated GIF made from the same video, 800 px wide, 12-15 fps, under 8 MB. GitHub plays GIFs inline but does not play committed MP4 files inline, so the README shows the GIF and links the MP4.
- Files live in each repo at `docs/media/` as `<repo>-demo.mp4`, `<repo>-demo.gif`, plus `screenshot-*.png`.
- Look: dark background matching each app, captions in white Inter/SF, no music, no stock footage.

## README template for each featured repo

1. Title, one-sentence pitch, badges only if real (live link, licence).
2. GIF preview (or screenshot), linking the MP4.
3. "Try it" link (live URL) if public.
4. "What it does": 3-5 plain bullets.
5. "How it works": a short paragraph and/or a small diagram.
6. "How I built it": the AI workflow in 3-5 sentences (which agents, what Keshav decided, what the agents did).
7. "Tech": one line.
8. Existing developer notes kept below a "For developers" heading. Never delete the repo's existing operational content; move it down.

## Branches

- `fpl-advisor`: branch `claude/portfolio-readme` (its proxy only accepts `claude/` branches). Keshav merges.
- `the-jerry-predictions`: branch `codex/portfolio-readme`. Keshav merges.
- All other repos: commit to `main`.

## Tasks

### Phase 0: control
- [x] 0.1 Survey all public repos and write this plan
- [x] 0.2 Keshav creates the profile repo `KeshavPeri/KeshavPeri` (public, empty) so this plan can live there
- [x] 0.3 Push this plan and `CODEX-HANDOFF.md` to the profile repo

### Phase 1: READMEs (text first, media slots marked)
- [x] 1.1 tickle README (none exists today)
- [x] 1.2 crickllion README rewrite (keep run instructions under "For developers")
- [x] 1.3 biz (Inflo) README (none exists today)
- [x] 1.4 fpl-advisor README rewrite (keep pipeline notes under "For developers"), on its branch
- [x] 1.5 the-jerry-predictions README rewrite, on its branch
- [x] 1.6 app-factory README (none exists today) explaining the Claude pipeline, linking codex-app-factory as the Codex version
- [x] 1.7 codex-app-factory README: add a short top section linking back to app-factory

### Phase 2: screenshots
- [x] 2.1 tickle, crickllion, Inflo: capture locally
- [x] 2.2 FPL Advisor, Jerry Predictions: capture from the live sites

### Phase 3: videos (the four main ones)
- [x] 3.1 Crickllion video + GIF
- [x] 3.2 Tickle video + GIF
- [x] 3.3 Inflo video + GIF
- [x] 3.4 FPL Advisor video + GIF
- [x] 3.5 App Factory pipeline diagram

### Phase 4: profile page
- [x] 4.1 Profile README in `KeshavPeri/KeshavPeri`: two-line intro, project grid with GIFs, links, "how I build" section
- [x] 4.2 Optional: 60-90 s portfolio reel stitched from the four videos, linked from the profile

### Phase 5: GitHub settings (needs Keshav signed in to GitHub)
- [x] 5.1 About box for each featured repo: description, website, topics
- [x] 5.2 Pin the six featured repos on the profile
- [ ] 5.3 Merge the two portfolio branches (fpl-advisor, the-jerry-predictions)
- [ ] 5.4 Decide on `biz`: its own CLAUDE.md says the repo should be private, but it is public with the full business design. Keshav and Devasri decide whether to keep it public.

## Notes for whoever continues

- Demo videos are made with a small Playwright + ffmpeg toolkit. Its source is in `tools/demo-kit/` in this repo: `host.html` is the title card / window / phone frame / captions page, `kit.py` records it with Chrome's screencast in slow motion and builds the MP4 and GIF, and `*_demo.py` are the per-app scripts. Run with `python3 -I tools/demo-kit/<app>_demo.py` after `pip install playwright && playwright install chromium`.
- FPL Advisor's live home screen shows real mini-league rivals' names. Do not film the live site. Film it with sample data instead.
- Tickle's daily schedule ran out on 30 Nov 2026 and its nightly jobs stopped on 26 Aug 2026; flagged to Keshav, not part of this plan.

## Log

- 2026-12-08 Claude: surveyed repos, wrote plan.
- 2026-12-08 Claude: profile repo created by Keshav; plan and Codex handoff pushed. Tickle demo video recorded (not yet committed).
- 2026-12-08 Claude: Tickle and Crickllion READMEs + demo videos pushed to main.
- 2026-12-08 Claude: Inflo README + video pushed to biz main. FPL Advisor README + sample-data video pushed to branch claude/portfolio-readme (needs merge, task 5.3).
- 2026-12-08 Claude: App Factory README + diagram and Codex App Factory summary pushed to main. Jerry README + sample-data screenshots pushed to branch codex/portfolio-readme (needs merge, task 5.3). Next: Phase 4 profile README, then Phase 5 settings.
- 2026-12-08 Claude: profile README pushed. Opened PRs to merge: fpl-advisor #288, the-jerry-predictions #18 (the FPL GIF on the profile shows once #288 is merged).
- 2026-12-08 Claude: About boxes (description, website, topics) set on 8 repos; pinned fpl-advisor, biz, crickllion, tickle, the-jerry-predictions, app-factory.
- 2026-12-08 Claude: 64-second portfolio reel at media/portfolio-reel.mp4, linked from the profile README. Remaining: 5.3 (Keshav merges fpl-advisor #288 and the-jerry-predictions #18) and 5.4 (biz public or private).
