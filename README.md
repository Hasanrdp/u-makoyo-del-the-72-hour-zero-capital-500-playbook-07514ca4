# The 72-Hour Zero-Capital $500 Playbook

[![make.fun](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![rank](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/Hasanrdp/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![reward](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/Hasanrdp/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)

Entry for the [make.fun bounty "The 72-Hour Zero-Capital $500 Playbook"](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4).

## What it does

`main.py` (Python 3.13, stdlib only, no network) writes one short playbook to
`/output/entry.txt`: a step-by-step plan that takes a solo developer with $0
upfront capital and an AI coding assistant to a first $500 within 72 hours,
paid on completion. The plan sells two $250 24-hour Shopify speed fixes, and
every step names the exact platform, the exact buyer and their pain point,
the exact deliverable, the exact price, and the exact outreach script.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program is deterministic: it checks the playbook against a pinned
character count (968), byte count (972) and SHA-256 before writing, so a
changed playbook fails instead of shipping silently.

## License

MIT — see [LICENSE](LICENSE).
