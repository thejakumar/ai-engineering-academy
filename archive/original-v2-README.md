# AI Engineering Academy — Three-track edition

Open **index.html** in Chrome, Edge or Firefox after extracting the complete ZIP. Keep `index.html` and `curriculum.js` in the same directory. You do not need internet access or a local server.

## Three learning tracks

- **90-Day Crash Course:** 90 prioritized lessons drawn from the full 52-module curriculum. Suggested pace: 90–120 minutes daily.
- **180-Day Career Builder:** 180 lessons, deeper coverage, implementation and review. Suggested pace: 60–90 minutes daily.
- **365-Day Deep Dive:** 365 sessions, covering foundations through production, AI architecture, security and advanced research. Suggested pace: 45–75 minutes daily.

The shorter tracks **do not simply stop after 90/180 days**: they cover the full range of modules at reduced depth. Switching modes preserves completion by original lesson ID and stored notes.

## Content included

Each of 365 days contains an identified topic, introductory explanation, practical scenario, visualization, daily exercise, module project, module code starter, checkpoint and a knowledge check. There are 52 thematic module labs. **Day 1 additionally has a longer, illustrated and interactive lesson with its own quiz and price simulator.** This is a curriculum and lab-based learning site, not 365 individually textbook-length chapters; some sessions share an adapted module-level starter example and common evaluation rubric.

## Progress and backups

Progress is stored locally using `localStorage`. Use **Settings → Export backup** to save both legacy Day 1 data and three-track progress (the upgrade adds a second downloaded JSON file). The three-track content files are included in the ZIP. Browser storage is not synchronized between devices or browsers.

The quiz and coding exercises run client-side or locally; the website does not execute Python. For a later hosted version, add user authentication plus server-side progress and lesson management.

## Files

- `index.html`: original deep Day 1 lesson plus updated three-track user interface.
- `curriculum.js`: in-browser version of all course content (no API required).
- `curriculum.json`: machine-readable lesson library for migration or expansion.
- `build_courses.py`, `upgrade.py`: curriculum construction and upgrade sources.
