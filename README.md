# Next 20 — Gwalior shoot plan

Pre-production plan for the next twenty reels in two batches (1–10, 11–20), shot in Gwalior. Each one is matched to a measured reference reel.

Open **`index.html`** in a browser (live at https://himanshushoot.vercel.app/):

- **Storyboards** at the top show all twenty references; tap any frame to step through it full size (← → / swipe, Esc to close).
- **Shot lists**: tap a row to tick it done on set. Ticks are saved on that device, and progress shows in the top bar.
- **Keys**: `1`–`0` jump to videos 1–10 · `Shift`+`1`–`0` to 11–20 · `P` places · `B` storyboards · `S` schedule · `N` needs · `J`/`K` next or previous · `?` for help.

The reference videos (`refs/`) are not in this repo. The players link to the original reels on Instagram instead.

`_work/` holds the analysis and the build scripts. `build_plan.py` regenerates the page from `plan_data.py` (batch 1) and `plan_data2.py` (batch 2), using the cuts, motion, grade and tempo measured by `analyze.py`.
