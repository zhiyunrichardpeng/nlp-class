# SFU CMPT 713: Natural Language Processing (Spring 2027)

Course website for **CMPT 713** (Graduate NLP) at Simon Fraser University, School of Computing Science.

Forked from [Anoop Sarkar's SFU NLP class](http://anoopsarkar.github.io/nlp-class) (originally forked from JHU MT class).

## Reusing Programming Homeworks Across Semesters

All programming assignments (`hw0`–`hw4`) are preserved in the repository as a **reusable homework bank** controlled centrally by `programming_homeworks` in `_config.yml`.

You can toggle, reorder, rename (`PA1`/`PA2` vs. `HW1`/`HW2`), change weights, or enable/disable written notebook reports for any future semester **without deleting or rewriting markdown files**.

### Quick CLI Usage (`manage_homeworks.py`)

```bash
# List all homeworks in the bank and see which ones are active vs. archived
py manage_homeworks.py list

# Spring 2027 setup: only Cross Attention (hw3 -> PA1) and Prefix Tuning (hw4 -> PA2), 4% each, auto-graded / no report
py manage_homeworks.py set hw3 hw4 --prefix PA --weight 4% --no-report

# Example future semester: reuse 3 homeworks (hw1, hw2, hw3) as HW1–HW3 with reports enabled
py manage_homeworks.py set hw1 hw2 hw3 --prefix HW --weight 4% --report

# Enable or update a single homework from the bank
py manage_homeworks.py enable hw2 --label PA3 --start "Feb 1, 2028" --due "Feb 15, 2028" --weight 4% --no-report

# Archive (disable) a homework without deleting its markdown file
py manage_homeworks.py disable hw2

# Roll semester metadata forward for a new term
py manage_homeworks.py semester "Fall 2027" --semcode 1277 --lastday "Dec 6, 2027"
```

When you toggle homeworks via `manage_homeworks.py` (or directly in `_config.yml`):
1. The **Homework dropdown** in `_layouts/default.html` automatically lists only `enabled: true` assignments.
2. The **Course Information** (`index.md`) grading section automatically updates the active assignment list, weights, and dates.
3. The **Schedule** (`schedule.md`) automatically renders links only for active `hwout_id` / `hwdue_id` entries.
4. Each homework page (`hw0.md`–`hw4.md`) uses `_includes/hw_header.html` to show active submission/auto-grading banners or an "Archived Homework" notice if disabled.

## Local Preview (Jekyll)

```bash
bundle install
bundle exec jekyll serve
```
