#!/usr/bin/env python3
"""Meter what a Claude Code session pulled into context.

Reads session transcripts, attributes every tool result to a source, and prints
markdown tables: one row per source, then totals by category. Impact ratings are
left blank on purpose - the agent fills them in.

Usage:
  context_audit.py                          # newest transcript for the current cwd
  context_audit.py --session <path.jsonl>   # one or more explicit transcripts
  context_audit.py --all-sessions           # every transcript for this cwd
  context_audit.py --since 2026-08-03T09:00 # only records at or after this stamp
  context_audit.py --cwd /path/to/repo      # transcripts for another workspace

Blind spots are reported, never hidden. See the skill's Blind spots rule.
"""
import argparse
import glob
import json
import os
import re
import sys

CHARS_PER_TOKEN = 4
SKILL_DIRS = ["~/.claude/skills", "~/.agents/skills"]
NAV_PATTERN = re.compile(r"^\s*(ls|find|wc|which|readlink|basename|dirname|tree)\b|rg\s+(-\w*l|--files)")


def transcript_dir(cwd):
    return os.path.expanduser("~/.claude/projects/" + re.sub(r"[^A-Za-z0-9]", "-", cwd))


def pick_transcripts(args):
    if args.session:
        return args.session
    d = transcript_dir(args.cwd or os.getcwd())
    found = sorted(glob.glob(os.path.join(d, "*.jsonl")), key=os.path.getmtime, reverse=True)
    if not found:
        sys.exit("no transcripts under " + d)
    return found if args.all_sessions else found[:1]


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        out = []
        for part in content:
            if isinstance(part, dict):
                out.append(part.get("text") or part.get("content") or "")
            else:
                out.append(str(part))
        return "".join(x if isinstance(x, str) else json.dumps(x) for x in out)
    if content is None:
        return ""
    return json.dumps(content)


def skill_on_disk(name):
    for base in SKILL_DIRS:
        p = os.path.join(os.path.expanduser(base), name, "SKILL.md")
        if os.path.exists(p):
            return p, os.path.getsize(p)
    return None, 0


def by_path(label):
    low = label.lower()
    if "/skills/" in low:
        return "skill"
    if "/notes/" in low:
        return "reference"
    return "code"


def classify(tool, label):
    if tool == "Skill":
        return "skill"
    if tool in ("Write", "Edit", "NotebookEdit"):
        return "output"
    if tool == "Read":
        return by_path(label)
    if tool == "Bash":
        if NAV_PATTERN.search(label):
            return "navigation"
        if re.search(r"\b(git|gh)\b", label):
            return "state"
        if re.search(r"[\w./-]+\.(kt|java|py|ts|js|kts|toml|json|xml|yaml|yml|sql|md)\b", label):
            return by_path(label)
        return "command"
    return "other"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--session", nargs="*", default=None)
    ap.add_argument("--all-sessions", action="store_true")
    ap.add_argument("--since", default=None)
    ap.add_argument("--cwd", default=None)
    ap.add_argument("--top", type=int, default=0, help="limit the per-source table to N rows")
    args = ap.parse_args()

    files = pick_transcripts(args)
    uses, rows = {}, []
    usage = {"input_tokens": 0, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0, "output_tokens": 0}
    attach_bytes = orphan_bytes = sidechain_bytes = 0
    records = 0
    compacted = False

    for path in files:
        for line in open(path, errors="replace"):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if args.since and (d.get("timestamp") or "") < args.since:
                continue
            records += 1
            if d.get("type") == "attachment":
                attach_bytes += len(json.dumps(d.get("attachment", d)))
            if "compact" in json.dumps(d.get("subtype", "")) or d.get("type") == "summary":
                compacted = True
            msg = d.get("message") or {}
            for k, v in (msg.get("usage") or {}).items():
                if k in usage and isinstance(v, int):
                    usage[k] += v
            content = msg.get("content")
            if not isinstance(content, list):
                continue
            for c in content:
                if not isinstance(c, dict):
                    continue
                if c.get("type") == "tool_use":
                    inp = c.get("input") or {}
                    label = (
                        inp.get("file_path")
                        or inp.get("command")
                        or inp.get("skill")
                        or inp.get("pattern")
                        or json.dumps(inp)[:120]
                    )
                    uses[c.get("id")] = (c.get("name"), " ".join(str(label).split()))
                elif c.get("type") == "tool_result":
                    size = len(text_of(c.get("content")))
                    use = uses.get(c.get("tool_use_id"))
                    if not use:
                        orphan_bytes += size
                        continue
                    tool, label = use
                    if d.get("isSidechain"):
                        sidechain_bytes += size
                    if tool == "Skill":
                        disk, size = skill_on_disk(label)
                        label = (disk or label) + "  [measured on disk]"
                    rows.append((tool, label, size, classify(tool, label)))

    reads = [r for r in rows if r[3] != "output"]
    reads.sort(key=lambda r: -r[2])
    est = lambda b: round(b / CHARS_PER_TOKEN)

    print("# Context audit\n")
    print("Sessions: " + ", ".join(os.path.basename(f) for f in files))
    print("Records parsed: %d. Tool results attributed: %d." % (records, len(rows)))
    if args.since:
        print("Window: records at or after " + args.since + ".")
    print("Estimator: bytes of tool-result text divided by %d." % CHARS_PER_TOKEN)
    print()

    print("## Per source\n")
    print("| Tool | Source | Bytes | Est tokens | Category | Impact |")
    print("|---|---|---|---|---|---|")
    shown = reads[: args.top] if args.top else reads
    for tool, label, size, cat in shown:
        print("| %s | %s | %d | %d | %s | rate me |" % (tool, label[:110], size, est(size), cat))
    if args.top and len(reads) > args.top:
        print("\n%d further rows omitted by --top." % (len(reads) - args.top))
    print()

    print("## Totals by category\n")
    print("| Category | Reads | Bytes | Est tokens |")
    print("|---|---|---|---|")
    cats = {}
    for _, _, size, cat in reads:
        n, b = cats.get(cat, (0, 0))
        cats[cat] = (n + 1, b + size)
    for cat, (n, b) in sorted(cats.items(), key=lambda kv: -kv[1][1]):
        print("| %s | %d | %d | %d |" % (cat, n, b, est(b)))
    total = sum(b for _, b in cats.values())
    print("| total | %d | %d | %d |" % (len(reads), total, est(total)))
    print()

    print("## Calibration and blind spots\n")
    fresh = usage["input_tokens"] + usage["cache_creation_input_tokens"]
    print("- Usage from the transcript: fresh input %d, cache read %d, output %d." % (fresh, usage["cache_read_input_tokens"], usage["output_tokens"]))
    print("- Estimated read tokens %d against fresh input %d. A large gap means prompt, schemas, and prose dominate, not reads." % (est(total), fresh))
    print("- Skill bodies are measured on disk, not from the transcript. Rows are marked.")
    print("- Attachment records (skill bodies, reminders, pasted files): %d bytes, not in the tables above." % attach_bytes)
    print("- Sub-agent reads: %d bytes, counted in the tables and flagged here." % sidechain_bytes)
    print("- Tool results with no matching call: %d bytes, unattributed." % orphan_bytes)
    if compacted:
        print("- COMPACTION DETECTED in this transcript. Earlier reads may be missing. Re-run with --all-sessions or state the gap in the audit.")
    if len(files) == 1:
        print("- One transcript read. If the phase spanned sessions, re-run with --all-sessions.")


if __name__ == "__main__":
    main()
