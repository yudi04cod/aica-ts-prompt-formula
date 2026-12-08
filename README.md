# aica-ts-prompt-formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/yudi04cod/aica-ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/yudi04cod/aica-ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable one-shot prompt formula for an AI coding agent to ship a clean, zero-bug TypeScript app — written to `/output/entry.txt`, 802 characters, deterministic, standard library only.

> You are a senior TypeScript engineer. Build [APP] for [USER] on [STACK] in one pass. Non-negotiable: strict mode on; no `any`, no `@ts-ignore`, no `as` casts — every value gets a named type. Handle every error explicitly: no empty catch, no unhandled promise; each failure returns a typed Result or a named error. Test every public function and every error path. Before you call it shipped, run `tsc --noEmit`, `npm run lint`, and `npm test` — all three must pass with zero warnings. Then verify yourself: re-run the full gate, fix every failure, and show the passing output, the test count, and a 3-line summary of what changed. If a requirement is unclear, choose the safest reading, note it, and keep building. Variants: `--strict` for greenfield, `--compat` allows one logged legacy `any` per file.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## How it works

`main.py` holds one hand-written formula and validates it before writing: non-empty, a single text of 1–1000 characters, valid UTF-8. It then writes the text to `/output/entry.txt` and reads it back to confirm the file holds exactly that text. No network, no randomness, no dependencies — the same output on every run.

---

<sub>Entered on [make.fun](https://make.fun/?ref=38m33ybw&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>
