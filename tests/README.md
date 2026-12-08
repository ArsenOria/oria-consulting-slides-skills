# Tests

Run the offline checks from the repository root with Python 3.9 or newer.

```sh
python3 -m unittest discover -s tests -v
python3 .github/scripts/validate_repo.py
```

Unit tests check the exact example output, rejected inputs, Markdown escaping, and threshold boundaries. The repository validator also runs the exact-output eval fixtures. Per-skill `prompt.md`, `expected.md`, and `runs.md` preserve the installed Claude Code checks. The `triggers.json` files list suggested positive and negative trigger prompts.

The offline checks exercise the inventory and brief, including source IDs. The source documents and rendered visual quality need a separate review.
