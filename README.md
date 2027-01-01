# Fact-Checked Content Agent

**An AI writer that isn't allowed to make things up.**

AI drafts fail quietly. The sentence reads well, the number is wrong, and nobody notices until a customer does. This setup gives the agent a fixed list of approved facts, tells it to mark every gap, and then checks the draft before a person reads it.

I run a version of this for weekly content drafts. This one is generic, and the sample brand is invented.

## How it works

```mermaid
flowchart LR
  F[Fact bank] --> A[Agent writes draft]
  B[Brief] --> A
  A --> C[check_draft.py]
  C -->|Problems| A
  C -->|Clean| H{Person reviews}
  H --> P[Publish]
```

**1. The fact bank.** Every claim has a source and a status:

| Status | What the agent may do |
|---|---|
| Verified | Use it |
| Historical | Leave it out until someone confirms it again |
| Do not use | Never use it |

**2. The agent** follows [agent/prompt.md](agent/prompt.md). When a fact is missing it writes `[NEEDS FACT: ...]` and moves on.

**3. The checker**, `check_draft.py`, flags:

- any number that isn't in a verified fact
- any number that belongs to an outdated or banned fact
- words the brand doesn't use
- gaps that still need a fact

## Try it

```
python3 check_draft.py sample/draft_bad.md --facts sample/fact_bank.csv --banned sample/banned_words.txt
python3 check_draft.py sample/draft_good.md --facts sample/fact_bank.csv --banned sample/banned_words.txt
```

Plain Python, nothing to install.

## Limits

- **It checks numbers written as digits, not meaning.** "The oldest brand in Dubai" is a claim with no number, so it gets through. So does "three" spelled out.
- A correct number used in the wrong sentence also passes. The report prints which fact each number matched, so a reviewer can spot it.
- The fact bank is only as good as the person maintaining it.

This is why the last step is a person.

## What stays human

Verifying the facts, deciding the angle and approving the final version.

---
Built by [Aanchal Khan](https://github.com/aanchal-khan) with Claude.
