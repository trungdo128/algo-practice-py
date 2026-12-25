# algo-practice-py

Classic data structures and algorithms implementations with automated unit tests in Python.

## Repository Structure

```text
algo-practice-py/
├── src/         # Core utility functions (20 modules)
├── modules/     # Domain helper modules (67 files)
├── exercises/   # Additional practice scripts (15 files)
├── notes/       # Study notes
└── tests/       # Unit test suites (68 test files)
```

## Key Modules

- `two_sum`: hash-map linear-time pair sum lookup.
- `prefix_sum`: cumulative prefix sum array builder.
- `sliding_max`: fixed-window sliding sum computation.
- `balanced_parens`: stack-based bracket matching validator.

## Requirements

- Python 3.10+ (standard library only, no external dependencies required)

## Running Tests

```bash
python -m unittest discover -s tests
```

## Notes

- Total commits on `main`: **184**
- Commit style follows [Conventional Commits](https://www.conventionalcommits.org/).
