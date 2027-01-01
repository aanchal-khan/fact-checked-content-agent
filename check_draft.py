"""Check a draft against a bank of verified facts.

Usage:
  python3 check_draft.py draft.md --facts fact_bank.csv --banned banned_words.txt
"""
import argparse
import csv
import re
import sys

NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?%?")
GAP = re.compile(r"\[NEEDS FACT:?\s*([^\]]*)\]", re.I)
LIST_MARKER = re.compile(r"^\s*\d+[.)]\s+", re.M)


def numbers(text):
    """Numbers in the text, without thousands commas."""
    return [n.replace(",", "") for n in NUMBER.findall(text)]


def load_facts(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [{k: (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]


def check(draft, facts, banned=()):
    verified, blocked = {}, {}
    for fact in facts:
        bucket = verified if fact["status"].lower() == "verified" else blocked
        for n in numbers(fact["claim"]):
            bucket.setdefault(n, fact)

    problems, matched = [], []
    gaps = [g.strip() for g in GAP.findall(draft)]
    body = LIST_MARKER.sub("", GAP.sub("", draft))
    for n in dict.fromkeys(numbers(body)):
        if n in verified:
            matched.append(f"{n}: {verified[n]['claim']}")
        elif n in blocked:
            problems.append(f"{n} comes from a fact marked '{blocked[n]['status']}': {blocked[n]['claim']}")
        else:
            problems.append(f"{n} is not in the fact bank.")
    for word in banned:
        if re.search(rf"\b{re.escape(word)}\b", body, re.I):
            problems.append(f"Banned word: {word}")
    problems += [f"Still needs a fact: {g}" for g in gaps]
    return problems, matched


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("draft")
    p.add_argument("--facts", required=True)
    p.add_argument("--banned")
    a = p.parse_args()
    banned = []
    if a.banned:
        with open(a.banned, encoding="utf-8") as f:
            banned = [line.strip() for line in f if line.strip()]
    with open(a.draft, encoding="utf-8") as f:
        problems, matched = check(f.read(), load_facts(a.facts), banned)
    if matched:
        print("Numbers matched to verified facts:")
        print("\n".join(f"- {m}" for m in matched))
    if problems:
        print("Fix before review:")
        print("\n".join(f"- {x}" for x in problems))
        sys.exit(1)
    print("Clean. Ready for a person to review.")


if __name__ == "__main__":
    main()
