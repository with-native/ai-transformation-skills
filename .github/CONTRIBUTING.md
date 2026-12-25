# Contributing

Bug reports, fixes and small improvements are welcome. For a new skill or a larger change, open an issue first so we can agree on it before you build it.

## Never include real company data

Use made-up examples in issues and pull requests. The finance department in `examples/` is made up, and you can use it for testing.

## Run the checks

You need Python 3.10 or later and nothing else:

```bash
python3 -m unittest discover -s tests
```

With Claude Code installed, also run `claude plugin validate . --strict`.

## What we look for

- One job for each skill, with a `description` that says when to use it and when not to.
- Plain words that an executive would use.
- No arithmetic left to the model. If a number matters, a script works it out and a test covers it.
- Missing facts stay marked as missing. Anything the AI proposes is marked as proposed.
- Anything adapted from another project goes in `THIRD_PARTY_NOTICES.md`, with its licence.
- The "Ground rules" section is the same in all six skills, so each one works alone. Change it in all of them.

By contributing, you agree that your work is released under the MIT License.
