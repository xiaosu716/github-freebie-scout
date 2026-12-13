# github-freebie-scout

An agent skill for scouting GitHub for genuinely useful AI tools, free
resources, and agent skills — verified before recommending, deduped
against what was already sent, and written up as a short digest with
the catches spelled out (card required, trial clocks, auto-billing,
hardware, account-risk tricks).

Born from a daily digest habit: every morning, look at yesterday's new
projects, pick 3–6 worth a human's time, and say plainly which to
claim now, which to wait on, and which to skip.

## Use

As a skill: drop this folder into your agent's skills directory; the
agent follows `SKILL.md`.

Standalone, the bundled scout script needs only Python 3:

```bash
python3 scripts/scout.py --days 2 --min-stars 10 --seen seen.txt
python3 scripts/scout.py --query "free api" --days 7 --format json
```

No GitHub token needed for light use; set `GITHUB_TOKEN` to raise the
search rate limit. `seen.txt` is one `owner/repo` per line — anything
listed there is skipped, so a daily digest never repeats itself.

## Principles

- Verify stars, activity, and license; label self-reported free
  quotas as untested until actually tested.
- Filter by the user's real constraints before recommending.
- No spammy account farming: no mass star/fork/follow, no templated
  comments. Engage only where it's genuine.
- If nothing good turned up, send nothing.

## License

MIT
