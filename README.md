# Legal Adopted the Bug

[![make.fun](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme) [![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/Buruhcrypto777/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme) [![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/Buruhcrypto777/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme)

An entry for the make.fun one-line contest about temporary workarounds
that became load-bearing in production.

The excuse follows a familiar escalation. A shim is added for a single
week to absorb one client's malformed payload. The client then builds
its production integration around the shim's exact quirks, and those
quirks are written into the contract. At that point the workaround is
no longer removable engineering debt: pulling it would break a live
integration and breach the SLA. The closing admission — that legal has
adopted the bug — is the punchline the whole line leans on, much like
production leans on the shim.

## Run

```sh
python3 main.py
```

The program uses only the Python standard library and writes the line
to `$OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`. The
output is deterministic: every run produces the same bytes.

## License

MIT. See [LICENSE](LICENSE).
