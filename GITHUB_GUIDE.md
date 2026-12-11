# Learning GitHub with this project

This repo is a real, useful tool, and also a hands-on tour of how open source works on GitHub.
Work through the sections in order. Each one tells you what to do and what you'll learn.

> You can delete this file once you're done. It's for you, not for your users.

---

## 1. Personal details

- [x] GitHub username (`Ryynno`) and author name filled in everywhere
- [x] Commits in this repo use your private GitHub address, `186193189+Ryynno@users.noreply.github.com`.
      It's set only for this repo, so your other projects keep their own settings.
- [ ] Replace `YOUR-CONTACT-EMAIL` in `CODE_OF_CONDUCT.md` with your new project email
- [ ] On GitHub, **Settings → Emails**: tick **Keep my email addresses private** and
      **Block command line pushes that expose my email**

💡 **Why the email matters:** every commit records an email address, and on a public repo anyone can
read it. Spammers scrape GitHub for addresses. The noreply address still links your commits to your
profile, but it doesn't reveal a real inbox.

To check which email this repo commits with:

```bash
git config user.email
```

---

## 2. Put the project on GitHub

1. Sign in at [github.com](https://github.com) and click **+ → New repository**.
2. Name it `freelance-invoice` and make it **Public**. **Don't** tick "Add a README" or a license,
   because you already have them.
3. Copy the commands under "…or push an existing repository from the command line" and run them in this
   folder. They look like this:
   ```bash
   git remote add origin https://github.com/Ryynno/freelance-invoice.git
   git branch -M main
   git push -u origin main
   ```
4. Refresh the page. Your README is now the front page of the project.

**What you learned:** a *remote* is a copy of your repo on another computer (here, GitHub). `push` sends
your commits there.

Optional: install the GitHub CLI (`winget install --id GitHub.cli`), then run `gh auth login`. It lets you
do most GitHub tasks from the terminal.

---

## 3. Donations and sponsorship 💖

### The Sponsor button (`.github/FUNDING.yml`)
That file adds a **❤️ Sponsor** button next to the Star button. You list the platforms you use, and
GitHub shows a popup linking to them. It doesn't handle money itself. It just points people to the right
place. Edit it, remove the `#` from the lines you use, commit, and push.

### Your options

| Platform | Good for | Notes |
|---|---|---|
| **GitHub Sponsors** | Monthly or one-time support from GitHub users | Built in to GitHub. You apply at [github.com/sponsors](https://github.com/sponsors), set up payouts (via Stripe, or a fiscal host if your country isn't supported), and fill in tax forms. Approval can take a few days or weeks. GitHub has historically taken no fee from sponsorships of personal accounts, but check the current terms. |
| **Ko-fi / Buy Me a Coffee** | Small one-time "tips" | Sign up in minutes, then paste your username into FUNDING.yml. Good to start with while waiting for GitHub Sponsors approval. |
| **Open Collective** | Projects with several maintainers or companies as donors | Transparent public budget. A "fiscal host" can hold the money for you. |
| **Liberapay** | Recurring donations, non-profit platform | Takes no cut beyond payment processing fees. |
| **`custom`** | Anything else, such as a PayPal link | Up to 4 links. |

### Setting up GitHub Sponsors, step by step
1. Turn on **two-factor authentication** (Settings → Password and authentication). It's required.
2. Go to [github.com/sponsors](https://github.com/sponsors) → **Get started** / **Join the waitlist**.
3. Fill in your **profile**: who you are, what you're building and why it matters.
4. Create **tiers**, for example:
   - $3/month: ☕ "Thanks!" with your name in the README
   - $10/month: 🧡 vote on the next feature
   - $100/month: 🏢 a company logo in the README
5. Connect a **payout account** and submit tax information. Your country decides which forms you need.
6. After approval, remove the `#` in front of `github: [Ryynno]` in FUNDING.yml.

⚠️ Until you're approved, the **Sponsor** links in the README and `pyproject.toml` lead to an empty page.
If you'd rather not show them yet, remove them and add them back after approval.

### Honest expectations
Most small projects earn little or nothing from donations at first. Sponsors come after **users**.
What helps most:
- Make the tool genuinely useful, with a good README and quick fixes for bugs
- Tell people where they are: freelancer forums, r/freelance, the Python community, a short blog post
- Thank sponsors publicly, for example in a "Sponsors" section of the README
- Companies sponsor tools they rely on, so a logo tier is often your best tier

⚠️ Donations are usually **taxable income**. Keep records, and check the rules in your country.

---

## 4. Make the repo welcoming

On GitHub open **Insights → Community Standards**. It's a checklist, and this project already ticks
almost everything:

| File | What GitHub does with it |
|---|---|
| `README.md` | The project's front page |
| `LICENSE` | Shows "MIT license" in the sidebar, so people know they can use the code |
| `CODE_OF_CONDUCT.md` | Linked from the sidebar and from new issues |
| `CONTRIBUTING.md` | Linked whenever someone opens an issue or pull request |
| `SECURITY.md` | Shown under the Security tab |
| `.github/ISSUE_TEMPLATE/` | Turns "New issue" into a menu with tidy forms |
| `.github/PULL_REQUEST_TEMPLATE.md` | Pre-fills every new pull request |

Also, under **Settings**:
- **About** (the ⚙️ next to "About" on the main page): add a description and *topics* such as
  `invoice`, `freelance`, `python`, `pdf`, `cli`. Topics help people find you.
- **General → Features**: tick **Discussions** for questions and ideas that aren't bugs.
- **Security → Private vulnerability reporting**: turn it on (SECURITY.md relies on it).
- **General → Social preview**: upload an image. It's what people see when your link is shared.

---

## 5. Contributing: the pull request workflow

Open source runs on **pull requests (PRs)**. Practise it on your own repo first, even when you work alone.

```text
main ──●────────────●── (merge)
        \          /
         ●──●──●──    your-branch  ← open a PR from here
```

1. Create a branch: `git checkout -b add-currency-symbols`
2. Make commits, then push: `git push -u origin add-currency-symbols`
3. On GitHub, click **Compare & pull request**.
4. Watch the **Tests** check run (GitHub Actions, from `.github/workflows/tests.yml`).
   It tests your code on Windows, macOS and Linux automatically.
5. Review the **Files changed** tab, then **Merge**, and delete the branch.

**When a stranger sends you a PR**, it comes from their *fork* (their copy of your repo). You:
- Read the changes and leave comments on specific lines (**Files changed → +**)
- Choose **Approve** or **Request changes**
- Merge once tests pass and you're happy. Thank them! First-time contributors remember it.

**Protect `main`** so nothing gets in without passing tests: Settings → Rules → Rulesets → New branch
ruleset → target `main` → tick **Require a pull request before merging** and **Require status checks to pass**.

### Try contributing to someone else's project
Find a project you use, look for a `good first issue` label, comment to ask if you can take it,
then **Fork → clone → branch → commit → push → open a PR**. It's the same loop, from the other side.

---

## 6. Starter issues to create

Open these as issues on your repo and add the **good first issue** label (Issues → Labels has it already).
They give newcomers an easy way in, and you can practise the workflow on them yourself.

1. **Support Unicode text (€, emoji, non-Latin names)** by bundling a free TTF font such as DejaVu Sans and
   calling `pdf.add_font()`. *(medium)*
2. **Add a `logo` field** that puts an image in the top-left corner. *(easy)*
3. **Show "PAID" across the invoice** when `paid = true`. *(easy)*
4. **Per-item tax rates**, for countries where some items are exempt. *(medium)*
5. **A `--open` flag** that opens the PDF after building it. *(easy)*
6. **Date format option**, for example `date_format = "%m/%d/%Y"` for US clients. *(easy)*
7. **Translations** for the invoice labels (`language = "es"`). *(medium)*

---

## 7. Releases and versions

When you've collected some changes:

1. Move the items under "Unreleased" in `CHANGELOG.md` into a new version heading.
2. Bump `__version__` in `src/freelance_invoice/__init__.py`. Use [Semantic Versioning](https://semver.org/):
   `0.1.0 → 0.1.1` for a bug fix, `→ 0.2.0` for a new feature, `→ 1.0.0` once it's stable.
3. Commit, then on GitHub go to **Releases → Draft a new release**, create the tag `v0.2.0`, click
   **Generate release notes**, and publish.

Later you could publish to **PyPI** so people can simply run `pip install freelance-invoice`. Search
"PyPI trusted publishing GitHub Actions" when you're ready.

---

## Glossary

| Word | Meaning |
|---|---|
| **Repository (repo)** | A project folder with its full history |
| **Commit** | A saved snapshot of changes, with a message |
| **Branch** | A separate line of work that doesn't affect `main` until merged |
| **Fork** | Your own copy of someone else's repo on GitHub |
| **Pull request** | A request to merge a branch (often from a fork) into a project |
| **Issue** | A bug report, idea or task |
| **GitHub Actions** | Automation that runs on GitHub's computers, such as our tests |
| **Maintainer** | Someone who reviews and merges changes, which is you here |
