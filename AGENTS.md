# HomeState — notes for AI agents (Codex and Claude)

HomeState (formerly "Home Food") is a private cooking + health PWA for two people, Gia and her boyfriend Sarangan.
Live: https://giazhaomaomaolover.github.io/home-food/

Two agents work on this repo: **Codex** and **Claude**. Read "Working together" before changing anything.

## Repo layout

This branch (`source`) holds the source. Branch `main` holds only the built site and is what GitHub Pages serves.
Never edit `main` by hand. It is overwritten by `scripts/deploy.sh`.

| Path | What |
|---|---|
| `shell2.html` | Page shell: all CSS, the splash (inline base64 video), the layout skeleton |
| `app2.js` | Core app: state `S`, router/tabs, Recipes, This week (plan), recipe page, shopping, i18n strings (`T.zh`/`T.en`) |
| `fitness.js` | Today tab, meal logging panel, supplements, workouts, quick-log sheet, Oura/Apple Health cards |
| `goals.js` | Me › Settings (targets, plan summary) |
| `trends.js` | Trends charts |
| `sync.js` | Supabase sync: pull, outbox ops (`Sync.op(...)`), realtime subscriptions |
| `helpers.js` | Quantity scaling and formatting (`scaled`, `fmtQty`) |
| `recipes/*.json` | One file per recipe (schema in `PROGRESS.md`) |
| `nutdb.py` | Nutrition table `N`: key → (kcal, P, C, F, …) per 100 g |
| `portion_fix.py` | Overlay applied at build time: per-recipe servings/type fixes |
| `i18n/` | English long text per recipe |
| `covers/` | Recipe cover images |
| `brand/` | Icon sources, splash video |
| `supabase/` | `schema.sql`, edge functions, `config.json` (project URL + publishable key only) |
| `batches/` | Archive of the scripts that first generated recipes. Do not re-run; edit `recipes/*.json` or `portion_fix.py` instead |

## Build and deploy

```bash
python3 build2.py      # recipes + JS + shell -> index.html (watch for MISSING EN / NEEDS LIGHT / LIGHT STILL HIGH)
python3 build_web.py   # index.html -> web/ (PWA: manifest, icons, service worker)
scripts/deploy.sh "what changed"   # builds, then publishes web/ to branch main
```

Requires Python 3 with Pillow. There are no unit tests. After a change, open `web/index.html` in a mobile-size
headless browser (390×844), check the console for errors, and click through the affected screens.

## Backend: Supabase

Project ref `thtlfizjynydzwwtbqac`.

- **Tables:** households, members, plan_entries (has `meal`: breakfast/lunch/dinner), intake_logs, favorites, saved_foods,
  shopping_checks, recipe_updates, health_daily, weigh_ins, workouts, photo_estimates, oura_states, oura_tokens, ingest_tokens.
- **Realtime:** plan_entries, shopping_checks, intake_logs, health_daily, favorites, saved_foods, recipe_updates, workouts.
- **Edge functions:** health-ingest (Apple Health shortcut), food-search, food-photo, place-search (Google Places),
  oura-start / oura-callback / oura-sync.
- **Schema changes:** add a migration and update `supabase/schema.sql` in the same commit.

## Rules

- **Secrets:** API keys, tokens and passwords live only in Supabase Secrets, set by Gia herself. Never commit one, never
  ask for one in chat, never print one. The publishable key in `supabase/config.json` is public by design.
- **Destructive database operations:** dropping or deleting data needs Gia's explicit OK first.
- **Language:** the UI is bilingual (zh/en). Every new string needs both. Talk to Gia in Chinese unless she writes otherwise.
- **Portions:** recipes give a normal one-meal amount per person. Meals over 650 kcal per person get a lighter version.
- **Splash and status bar:** the splash, `theme-color` and manifest colours are all `#F4F4F2`. Changing one causes a
  status-bar flash on iOS.

## Working together

1. **Start:** `git pull origin source` before every task.
2. **Ownership:** keep changes small and focused. One feature per commit, with a clear message.
3. **Finish:** push to `source` first, then deploy. Deploy only from a pushed, clean `source` commit, so the live site
   always matches the source.
4. **Handoff:** if you stop mid-task, leave a short note at the top of `HANDOFF.md` (what's done, what's next, any
   gotchas) and push it.
5. **Conflicts:** don't reformat files you didn't need to touch. Large reformatting makes the other agent's work
   conflict.
