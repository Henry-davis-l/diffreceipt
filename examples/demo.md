# Example: hand off a Codex change for review

A staged tweak, a later unstaged tweak, a large generated file, and a new untracked test. Run `diffreceipt --max-bytes 500` to get a receipt like this.

| Layer | Path | Result |
| --- | --- | --- |
| Staged | `.env` | Protected path |
| Staged | `app.py` | Included |
| Staged | `generated.json` | Omitted: patch budget |
| Unstaged | `app.py` | Included |
| Untracked | `test_app.py` | Names only |

The packet contains both patches for `app.py`, not the generated file or the contents of the new test. Stage the test file and rerun before saying the test was reviewed.
