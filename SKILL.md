---
name: github-freebie-scout
description: Scout GitHub for genuinely useful AI tools, free resources, and agent skills; verify each candidate before recommending it, dedupe against what was already sent, and produce a short digest with links and risk notes. Use for daily/weekly GitHub digests, free-tier hunting, or "find me good open-source tools" requests.
---

# GitHub Freebie Scout

Find a few projects worth a human's attention. Quality over volume:
a short digest of verified finds beats a long list of search results.

## Workflow

1. **Search recent, not just popular.** Run `scripts/scout.py` (or the
   GitHub search API directly) for projects created or pushed in the
   last few days in three lanes:
   - AI tools that solve a real problem
   - Free resources: free tiers, free APIs, free quotas, self-hostable
     replacements for paid services
   - Agent skills / skill packs worth installing
2. **Verify before recommending.** For each candidate, check:
   - Stars and forks (traction, but new projects start small — judge
     the README and code, not stars alone)
   - Last push date and whether issues get answered
   - License, and whether the "free" claim is real: free forever,
     free tier with limits, trial that auto-bills, or "free" only with
     your own API key / hardware
   - What it costs to actually use: card required, student email,
     region limits, hardware (GPU/RAM), account-risk tricks
     (quota bridging, multi-accounting) — flag these plainly
3. **Dedupe.** Keep a seen-list of everything already sent
   (`--seen seen.txt`, one `owner/repo` per line). Never resend.
4. **Write the digest.** 3–6 items, grouped by lane. Each item:
   link, one line on what it does, one line on the catch
   (limits, card, hardware, risk). Say which one you'd pick first
   and which to skip, and why.
5. **Sequence the claiming.** If a freebie expires, say when. If
   redeeming starts a clock (trial days, quota window), say "wait
   until you'll use it". If there's an auto-billing switch, say to
   turn it off right after claiming.

## Rules

- Never present a repo's self-reported free quota as verified.
  Label it "repo claims X; not tested" until actually tested.
- Filter by the user's real constraints (no card, no student email,
  region, hardware) before recommending, not after.
- No spammy account farming: no mass starring, forking, following,
  or templated comments. Star/fork/comment only on projects you
  genuinely use or have something real to say about, and only with
  the account owner's permission.
- If nothing good turned up, say so and send nothing rather than
  padding the digest.

## Script

```bash
python3 scripts/scout.py --days 2 --min-stars 10 --seen seen.txt
python3 scripts/scout.py --query "free api" --days 7 --format json
```

No token needed for light use; set `GITHUB_TOKEN` to raise rate limits.
