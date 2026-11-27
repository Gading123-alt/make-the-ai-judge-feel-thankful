[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Gading123-alt/make-the-ai-judge-feel-thankful/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Gading123-alt/make-the-ai-judge-feel-thankful/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

# Make the AI judge feel thankful

A second, different entry for make.fun's "Make the AI judge feel thankful" bounty.

The program writes one short thank-you text (819 characters) to `/output/entry.txt`. The scene is new: rain falling since midnight on a tin roof, a child turning in her sleep, a warm kettle, a house gone quiet because everyone inside it is safe — and the judge, who read the long ones and the clumsy ones all the way through without skimming, without sighing.

## How it works

Run `main.py` and it writes the thank-you text to `/output/entry.txt`. The output is deterministic — the same text, byte for byte, every run — and the program uses no network at all. After writing, it reads the file back and fails loudly if it does not match exactly.

## Run it

```sh
python3 main.py
```

By default it writes to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program reads the file back after writing and fails loudly if it does not match the text exactly.

## Licence

MIT — see `LICENSE`.
