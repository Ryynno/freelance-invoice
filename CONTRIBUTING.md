# Contributing to freelance-invoice

Thanks for wanting to help! 🎉 This project is beginner-friendly. If this is your first open-source
contribution, you're very welcome here, and nobody expects perfection.

## Ways to help (not all of them involve code)

- 🐛 **Report a bug.** [Open an issue](https://github.com/Ryynno/freelance-invoice/issues/new/choose) and pick "Bug report".
- 💡 **Suggest a feature.** Open an issue and pick "Feature request".
- 📖 **Improve the docs.** Typos and unclear sentences in the README are worth fixing.
- 🧑‍💻 **Write code.** Issues labelled [`good first issue`](https://github.com/Ryynno/freelance-invoice/labels/good%20first%20issue) are a good place to start.
- 💬 **Answer questions** from other users in issues or Discussions.

For anything bigger than a small fix, please **open an issue first** so we can agree on the idea before you spend time on it.

## Making a code change, step by step

1. **Fork** the repository using the *Fork* button on GitHub. This makes your own copy.
2. **Clone** your fork and go into it:
   ```bash
   git clone https://github.com/<your-username>/freelance-invoice.git
   cd freelance-invoice
   ```
3. **Set up** a virtual environment and install the project with its test tools:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # macOS / Linux
   pip install -e ".[dev]"
   ```
4. **Create a branch** for your change:
   ```bash
   git checkout -b fix-date-format
   ```
5. **Make your change**, and add or update a test in `tests/` for it.
6. **Run the tests** and make sure they all pass:
   ```bash
   pytest
   ```
7. **Commit and push** to your fork:
   ```bash
   git add .
   git commit -m "Fix date format on US Letter invoices"
   git push -u origin fix-date-format
   ```
8. **Open a pull request** on GitHub. You'll see a "Compare & pull request" button. Fill in the template
   and link the issue it fixes (write `Fixes #12`, using the issue's number).

The tests run automatically on your pull request. A maintainer will review it and may suggest changes.
That's a normal part of the process, not a rejection.

## How the code is organised

| File | What it does |
|---|---|
| `src/freelance_invoice/model.py` | Reads the invoice file, checks it, and does the money math |
| `src/freelance_invoice/pdf.py` | Draws the PDF |
| `src/freelance_invoice/cli.py` | The `new`, `check` and `build` commands |
| `tests/` | Automated tests, run with `pytest` |

## Style

- Keep it simple and readable. Many contributors are learning.
- Use `Decimal` for money, never `float`.
- Error messages should tell the user how to fix the problem, in plain words.
- Add a line to `CHANGELOG.md` under "Unreleased" describing your change.

## Code of Conduct

By taking part you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).
