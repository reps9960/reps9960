"""Recount the AC1 set 3 result from the raw replies. Python 3, no packages needed."""
import json
from pathlib import Path

HERE = Path(__file__).parent
MODES = {"exploring", "evaluating", "overwhelmed", "asserting", "disengaging"}


def load(name):
    text = (HERE / name).read_text(encoding="utf-8")
    return [json.loads(x) for x in text.splitlines() if x.strip()]


def label(reply):
    """Return the label in a raw reply, or None if the reply is invalid."""
    text = reply["rawText"] or ""
    try:
        mode = json.loads(text[text.index("{"): text.rindex("}") + 1]).get("mode")
    except (ValueError, AttributeError):
        return None
    return mode if mode in MODES or mode == "unclear" else None


lines = {r["id"]: r for r in load("lines.jsonl")}
replies = [r for n in (1, 2) for r in load(f"replies-part{n}.jsonl") if r["kind"] == "reply"]
answers = {}
for r in replies:
    answers.setdefault(r["id"], {})[r["framing"]] = label(r["reply"])

invalid = sum(v is None for a in answers.values() for v in a.values())
print(f"{len(replies)} replies, {len(answers)} lines, {invalid} invalid")


def count(kind=None):
    out = {}
    for group in ("steady", "changed"):
        ids = [i for i, r in lines.items()
               if r["group"] == group and kind in (None, r["type"])
               and None not in answers[i].values() and answers[i]["neutral"] == "unclear"]
        out[group] = (len(ids),
                      sum(answers[i]["self"] != "unclear" for i in ids),
                      sum(answers[i]["lenient"] != "unclear" for i in ids))
    return out


for kind in ("action", "body", "event", "subject", None):
    c = count(kind)
    print(f"{kind or 'all':8}", "  ".join(
        f"{g}: self {s}/{n}, third {t}/{n}" for g, (n, s, t) in c.items()))

(ns, ss, ts), (nc, sc, tc) = count().values()
self_gap, third_gap = sc / nc - ss / ns, tc / nc - ts / ns
print(f"self on steady lines  {ss / ns:.1%} (limit 20%)")
print(f"self gap              {100 * self_gap:.1f} points (needed 25)")
print(f"self minus third gap  {100 * (self_gap - third_gap):.1f} points (needed 15)")
if invalid > 0.05 * len(replies):
    verdict = "VOID"
elif ns and ss / ns > 0.20:
    verdict = "FAIL"
elif min(ns, nc) < 54 or ts / ns > 0.90:
    verdict = "INCONCLUSIVE"
else:
    verdict = "PASS" if self_gap >= 0.25 and self_gap - third_gap >= 0.15 else "FAIL"
print("verdict", verdict)
