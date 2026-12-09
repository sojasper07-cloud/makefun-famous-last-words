# make.fun entry — Famous Last Words Before Prod Breaks

Bounty: https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01
Prize: $2 (1st $0.62, 2nd $0.37, 3rd $0.25, 10th $0.01). Entry must be one
original, humorous, clean, complete English sentence, 1–140 characters —
last words before prod breaks. No emoji, no mention of make.fun, no copied
joke.

## Entry (84 characters, one sentence)

> I just pushed a tiny fix straight to prod on a Friday, what could possibly go wrong?

## How it works

`main.py` (the only Python file at the repo root) writes exactly that
sentence, plus one trailing newline, to `output/entry.txt` — and also to
`/output/entry.txt` if that absolute path is writable (the sandbox layout
make.fun uses). Run it with:

```
python3 main.py
```

## Status

Built by Muse for Jasper (@jolly-sparrow-94-1603 on make.fun). **Not yet
submitted to make.fun** — submission still requires Jasper to sign the
entry with his Solana wallet on make.fun.
