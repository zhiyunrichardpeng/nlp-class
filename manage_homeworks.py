#!/usr/bin/env python3
"""
Reusable Programming Homework Manager for the SFU CMPT 713 NLP Course Website.

Allows the instructor to quickly activate, deactivate, reorder, rename, and
configure programming assignments from the homework bank (`hw0`–`hw4` or newly
added assignments) across semesters without deleting or rewriting homework files.

Usage examples:
    # Show all homeworks in the bank and their active/archived status
    py manage_homeworks.py list

    # Select which homeworks to use for a semester (auto-labels PA1, PA2, ...)
    py manage_homeworks.py set hw3 hw4 --prefix PA --weight 4% --no-report

    # Reuse 3 homeworks for a future semester with reports enabled
    py manage_homeworks.py set hw1 hw2 hw3 --prefix HW --weight 4% --report

    # Enable or update a single homework from the bank
    py manage_homeworks.py enable hw2 --label PA3 --start "Feb 1, 2028" --due "Feb 15, 2028" --weight 4% --no-report

    # Disable (archive) a homework without deleting its markdown file
    py manage_homeworks.py disable hw2

    # Roll semester metadata forward for a new term
    py manage_homeworks.py semester "Fall 2027" --semcode 1277 --lastday "Dec 6, 2027"
"""

import argparse
import sys
from pathlib import Path
import yaml

REPO_ROOT = Path(__file__).resolve().parent
CONFIG_PATH = REPO_ROOT / "_config.yml"


def load_config():
    if not CONFIG_PATH.exists():
        raise FileNotFoundError(f"Could not find {CONFIG_PATH}")
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def save_config(cfg):
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f, sort_keys=False, allow_unicode=True, width=100)


def cmd_list(args):
    cfg = load_config()
    hws = cfg.get("programming_homeworks", [])
    print(f"Course: {cfg.get('course_code', 'CMPT 713')} — {cfg.get('semester', '')} (semcode: {cfg.get('semcode', '')})")
    print(f"Platform: {cfg.get('platform', 'Canvas')} | Team size: {cfg.get('group', {}).get('minsize', 2)}–{cfg.get('group', {}).get('maxsize', 6)}\n")
    print(f"{'ID':<6} {'Status':<10} {'Label':<6} {'Weight':<7} {'Report?':<9} {'Title':<35} {'Start -> Due'}")
    print("-" * 105)
    for hw in hws:
        status = "ACTIVE" if hw.get("enabled") else "archived"
        rep = "Yes" if hw.get("report_required") else "No"
        dates = f"{hw.get('startdate', 'TBD')} -> {hw.get('deadline', 'TBD')}"
        print(f"{hw['id']:<6} {status:<10} {hw.get('label', ''):<6} {hw.get('weight', ''):<7} {rep:<9} {hw.get('title', ''):<35} {dates}")


def cmd_set(args):
    cfg = load_config()
    hws = cfg.get("programming_homeworks", [])
    by_id = {hw["id"]: hw for hw in hws}

    missing = [hid for hid in args.hw_ids if hid not in by_id]
    if missing:
        print(f"Error: Unknown homework ID(s): {', '.join(missing)}. Available: {', '.join(by_id.keys())}", file=sys.stderr)
        sys.exit(1)

    selected_set = set(args.hw_ids)
    # Disable all first
    for hw in hws:
        hw["enabled"] = False

    # Re-order so enabled ones follow requested order while keeping archived ones intact
    ordered = []
    for idx, hid in enumerate(args.hw_ids, start=1):
        hw = by_id[hid]
        hw["enabled"] = True
        hw["label"] = f"{args.prefix}{idx}"
        if args.weight:
            hw["weight"] = args.weight
        if args.report is not None:
            hw["report_required"] = args.report
        if args.autograded is not None:
            hw["autograded"] = args.autograded
        ordered.append(hw)

    for hw in hws:
        if hw["id"] not in selected_set:
            ordered.append(hw)

    cfg["programming_homeworks"] = ordered
    save_config(cfg)
    summary = ", ".join(f"{by_id[h]['label']} ({h})" for h in args.hw_ids)
    print(f"Updated active programming homeworks: {summary}")
    cmd_list(args)


def cmd_enable(args):
    cfg = load_config()
    hws = cfg.get("programming_homeworks", [])
    target = next((hw for hw in hws if hw["id"] == args.hw_id), None)
    if not target:
        print(f"Error: Unknown homework ID {args.hw_id!r}. Available: {[h['id'] for h in hws]}", file=sys.stderr)
        sys.exit(1)

    target["enabled"] = True
    if args.label:
        target["label"] = args.label
    if args.weight:
        target["weight"] = args.weight
    if args.start:
        target["startdate"] = args.start
    if args.due:
        target["deadline"] = args.due
    if args.report is not None:
        target["report_required"] = args.report
    if args.autograded is not None:
        target["autograded"] = args.autograded

    save_config(cfg)
    print(f"Enabled {target['id']} as {target['label']}: {target['title']}")


def cmd_disable(args):
    cfg = load_config()
    hws = cfg.get("programming_homeworks", [])
    target = next((hw for hw in hws if hw["id"] == args.hw_id), None)
    if not target:
        print(f"Error: Unknown homework ID {args.hw_id!r}.", file=sys.stderr)
        sys.exit(1)

    target["enabled"] = False
    save_config(cfg)
    print(f"Archived (disabled) {target['id']} ({target['title']}). File {target.get('source_file')} is preserved.")


def cmd_semester(args):
    cfg = load_config()
    cfg["semester"] = args.semester
    if args.semcode is not None:
        cfg["semcode"] = args.semcode
    if args.lastday:
        cfg["lastday"] = args.lastday
    if args.term_dates:
        cfg["calendar_term_dates"] = args.term_dates
    if args.canvas_url:
        cfg["canvas"] = args.canvas_url
        cfg["forum"] = args.canvas_url
        cfg.setdefault("hwsubmit", {})["url"] = args.canvas_url
        cfg.setdefault("project_dates", {})["submit_url"] = args.canvas_url
    save_config(cfg)
    print(f"Updated semester settings to {cfg['semester']} (semcode={cfg['semcode']}).")


def build_parser():
    p = argparse.ArgumentParser(description="Manage reusable programming homeworks for CMPT 713 website.")
    sub = p.add_subparsers(dest="command", required=True)

    sp_list = sub.add_parser("list", help="List all homeworks in the bank and their status.")
    sp_list.set_defaults(func=cmd_list)

    sp_set = sub.add_parser("set", help="Activate an ordered set of homeworks for the semester (disables all others).")
    sp_set.add_argument("hw_ids", nargs="+", help="Homework IDs to enable in order (e.g., hw3 hw4)")
    sp_set.add_argument("--prefix", default="PA", help="Label prefix (default: PA -> PA1, PA2, ...)")
    sp_set.add_argument("--weight", help="Weight per assignment (e.g., 4%%)")
    sp_set.add_argument("--report", dest="report", action="store_true", default=None, help="Require written notebook report")
    sp_set.add_argument("--no-report", dest="report", action="store_false", help="Auto-graded only; no report required")
    sp_set.add_argument("--autograded", dest="autograded", action="store_true", default=None)
    sp_set.add_argument("--no-autograded", dest="autograded", action="store_false")
    sp_set.set_defaults(func=cmd_set)

    sp_en = sub.add_parser("enable", help="Enable and configure a single homework from the bank.")
    sp_en.add_argument("hw_id", help="Homework ID (e.g., hw1, hw2, hw3, hw4)")
    sp_en.add_argument("--label", help="Display label (e.g., PA3, HW1)")
    sp_en.add_argument("--weight", help="Weight (e.g., 4%%)")
    sp_en.add_argument("--start", help="Start date string")
    sp_en.add_argument("--due", help="Due date string")
    sp_en.add_argument("--report", dest="report", action="store_true", default=None)
    sp_en.add_argument("--no-report", dest="report", action="store_false")
    sp_en.add_argument("--autograded", dest="autograded", action="store_true", default=None)
    sp_en.add_argument("--no-autograded", dest="autograded", action="store_false")
    sp_en.set_defaults(func=cmd_enable)

    sp_dis = sub.add_parser("disable", help="Disable (archive) a homework without deleting its file.")
    sp_dis.add_argument("hw_id", help="Homework ID to disable")
    sp_dis.set_defaults(func=cmd_disable)

    sp_sem = sub.add_parser("semester", help="Update semester metadata in _config.yml.")
    sp_sem.add_argument("semester", help="Semester display name (e.g., 'Fall 2027')")
    sp_sem.add_argument("--semcode", type=int, help="SFU term code (e.g., 1277)")
    sp_sem.add_argument("--lastday", help="Last day of classes")
    sp_sem.add_argument("--term-dates", help="Term date range string")
    sp_sem.add_argument("--canvas-url", help="Canvas course URL")
    sp_sem.set_defaults(func=cmd_semester)

    return p


if __name__ == "__main__":
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)
