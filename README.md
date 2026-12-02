# Duskline Dinner Table

Entry for make.fun bounty **The Dinner Table Argument Line**
(`u-hamsyh-the-dinner-table-argument-line-7ea9b9b1`).

## Entry

> Pineapple on pizza is fine — the real crime is cutting the crust off, throwing away the handle and calling it taste.

One sentence, 116 characters: an unpopular food opinion sharp enough to
start an argument at any dinner table.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` is Python 3.13 stdlib only. It writes only to
`$MAKEFUN_OUTPUT_DIR` and exits 0 when that variable is unset or the
directory cannot be written.
