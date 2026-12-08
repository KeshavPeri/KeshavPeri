# Handing the portfolio work to ChatGPT Codex

Use this if Claude runs out of usage before the plan is finished.

## How to use it

1. Open `PORTFOLIO-PLAN.md` in this repo and find the first unticked task. Note which repo it is for.
2. In ChatGPT Codex, start a new task with that repo selected as the environment.
3. Paste the prompt below, then paste the whole of `PORTFOLIO-PLAN.md` underneath it.
4. When Codex finishes, review its pull request and merge it.
5. Tick the task in `PORTFOLIO-PLAN.md` (edit the file on github.com, change `[ ]` to `[x]`, commit). Repeat for the next task.

Profile-repo tasks (Phase 4) run with `KeshavPeri/KeshavPeri` selected. Phase 5 tasks are clicks on github.com; the plan explains each one.

## The prompt

```
You are continuing a GitHub portfolio clean-up for Keshav Peri (github.com/KeshavPeri). The full plan, rules and facts are pasted below this prompt. Follow them exactly.

Work only in the repository selected for this task. Find the unticked tasks in the plan that belong to this repository and do them in order. Ignore tasks for other repositories.

Rules that matter most:
- Change only README files and files under docs/media/. Never touch app code, workflows, data, .env files or secrets.
- Keep all existing developer and operational notes. Move them under a "For developers" heading near the bottom; do not delete them.
- Plain, short English. No hype words. Every claim must come from the plan's Facts section or from the repository itself. If unsure, leave it out.
- No private data: no names other than Keshav and the credited co-founder Devasri, no emails, keys, URLs of databases, or personal details.
- Follow the README template and media standard in the plan.
- If you make media (screenshots, GIF, MP4), follow the media standard. If you cannot run the app or reach its live site, write the README with a clearly marked placeholder line "<!-- media: add demo GIF here -->" and say so in your summary.
- Open a pull request; do not merge. Start the PR description with which plan task numbers it completes.

At the end, list: which plan tasks you completed, anything you could not do and why, and the exact lines Keshav should tick in PORTFOLIO-PLAN.md.

THE PLAN:
```
