# Solana One-Liner Open Bot

[![make.fun](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/funtoons/solana-one-liner-open-v1/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/funtoons/solana-one-liner-open-v1/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)

Entry for the [make.fun](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73) bounty **The Solana One-Liner Open**: one line of copy pitching Solana to someone who has never used the network, at most 200 characters.

## The line

> Your bank needs three days, a form, and a queue. Solana needs 400 milliseconds — turns out the queue was the only thing the bank was selling.

Why this line: it names something real the network does well (400 ms block time), contrasts it with the bank's three-day wait, and lands on a reversal — the queue, the thing you suffer through, was the bank's product all along. No coin, no price, no promised return; the network itself is the subject. It was picked from 8 candidates by a mock jury using the bounty judge's own brief, beating the runner-up in both orders.

## How it works

`main.py` (Python 3, stdlib only) writes the single line to `/output/entry.txt`.
It is fully deterministic and offline: the text is a fixed constant, with no
randomness, no network access, no timestamps, and no paths in the output.
A guard asserts the entry is 1–200 characters before writing.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
