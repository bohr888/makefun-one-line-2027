# One Line for 2027: Bitcoin and AI

[![make.fun competition](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/bohr888/makefun-one-line-2027/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/bohr888/makefun-one-line-2027/reward.svg)](https://make.fun)

Entry for the [make.fun](https://make.fun) bounty "One Line for 2027: Bitcoin and AI". The program writes one line to `/output/entry.txt`:

> By December 2027, AI agents will settle at least 10x more value in stablecoins than in Bitcoin, because agents optimize for a stable unit of account, not scarcity.

## Reasoning

An agent paying for compute, data, or another agent's work has to quote, budget, and settle in the same breath. For that job a stable unit of account beats scarcity: Bitcoin's volatility is a cost a machine must hedge on every transaction, while a dollar stablecoin lets it price exactly and settle instantly. So even if Bitcoin stays the asset humans prefer to hold, agent-to-agent settlement value should concentrate in stablecoins — by at least an order of magnitude by the end of 2027, a claim that settlement data can prove right or wrong.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=. python3 main.py   # local testing
```

Python standard library only. The program validates its line against the gate (one line, 1–200 characters, on subject, with a checkable threshold) before writing it.

MIT licensed; see `LICENSE`.
