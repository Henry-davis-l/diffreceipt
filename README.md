# DiffReceipt

**Give a reviewer your Git changes and a receipt for what you left out.**

An agent finished coding. You want a second reviewer, but the patch is too big to paste,
some edits are staged and others aren't, and the new test file might not be tracked yet.
DiffReceipt bundles whole per-file patches and lists **every omitted path and why**
before any code. It does not perform the review or call a model.

[See a real example →](examples/demo.md) · [中文说明](README.zh-CN.md)

The report starts like this:

| Scope | Path | Result |
|---|---|---|
| Staged | `app.py` | Included |
| Staged | `generated.json` | Omitted: patch budget |
| Unstaged | `app.py` | Included |
| Untracked | `test_app.py` | Omitted: names only |

## Run it

From a checkout of DiffReceipt, install locally (Python 3.9+, Git 2.30+):

```sh
python -m pip install .
cd /path/to/the/repo-you-want-reviewed
diffreceipt > ../review.md
```

No install: run `python /path/to/diffreceipt/diffreceipt.py` from the repo to review.
Write reports outside that repo so they don't show up as new untracked files.

| Command | Result |
|---|---|
| `diffreceipt` | Show the index and working-tree patches as separate layers |
| `diffreceipt --base main --max-bytes 12000` | Show net changes from local `main` to the current working tree |
| `diffreceipt --exclude 'vendor/*' --format json` | Return a structured receipt for tooling |
| `diffreceipt --max-bytes 0` | Produce an inventory without any patch content |
| `diffreceipt --require-complete` | Still write the receipt; exit 2 when any listed item lacks a patch |

Use `--base origin/main` for a specific remote-tracking ref, or pass an explicit
merge base (e.g., `git merge-base HEAD origin/main`). DiffReceipt doesn't fetch.
By default it doesn't report committed changes unless you pass `--base`.

### What the receipt means

- Patch budgets are UTF-8 patch bytes, not token counts and not total report size. The
  inventory itself isn't capped by the patch budget.
- Files are processed in sorted path order, staged first. If a patch won't fit,
  it is omitted whole; later smaller patches can still fit. A file can appear in
  both layers.
- Binaries, unresolved conflicts and protected file types aren't included as patches.
  Git-ignored untracked files aren't listed; other untracked files are **names only**.
  Stage a new file you want included. Renames appear as add/delete.
- There is no upload, model, API key or runtime Python dependency. Use trusted local
  checkouts: Git can honor repository configuration, including configured filters.
- This is **not a secret scanner**. Protected paths and a few recognizable credential
  patterns trigger whole-patch omission, but filenames, unrecognized secrets,
  comments and nearby context can still be exposed. Inspect before sharing.
- JSON output uses `schema_version: 1`. Every entry has a `layer` and `path`,
  then either `patch` / `patch_bytes` or a human-readable `omitted` reason.

## Contribute

Run `python -m unittest discover -s tests -v`. A small synthetic repository that
reproduces the problem makes a great issue. Do not attach private diffs or credentials.
See [maintenance notes](MAINTAINING.md) for release and feedback priorities.

MIT licensed.
