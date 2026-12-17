# Delete Prod, Say Please

A one-line entry: the politest possible note an AI agent could leave after
accidentally deleting the production database.

## Run

```sh
python3 main.py
```

This writes a single UTF-8 line (plus a trailing newline) to
`/output/entry.txt`, creating the output directory if needed.
Set `OUTPUT_PATH` to override the destination, e.g. for local testing:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

Pure Python standard library; no dependencies.
