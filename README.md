# freelance-invoice

[![Tests](https://github.com/Ryynno/freelance-invoice/actions/workflows/tests.yml/badge.svg)](https://github.com/Ryynno/freelance-invoice/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Sponsor](https://img.shields.io/badge/Sponsor-%E2%9D%A4-ea4aaa)](https://github.com/sponsors/Ryynno)

**Turn a simple text file into a professional PDF invoice.** It's free, works offline, and has no account or subscription.

Freelancers, contractors and small businesses often pay monthly for invoicing software, or wrestle with
spreadsheet templates. With `freelance-invoice` you write your invoice in a short, readable text file
and run one command to get a clean PDF you can email to your client.

## Features

- 📝 Invoices are plain text files ([TOML](https://toml.io)), so they're easy to edit, copy and keep in folders
- 🧮 Totals, tax and discounts are calculated for you, with exact money math (no rounding surprises)
- 📄 Produces a tidy A4 or US Letter PDF
- 💬 Gives clear error messages when something in the file is wrong
- 🔒 Runs on your computer, and your client data never leaves it

## Install

You need [Python](https://www.python.org/downloads/) 3.11 or newer.

```bash
pip install git+https://github.com/Ryynno/freelance-invoice
```

## Quick start

```bash
freelance-invoice new invoice.toml      # creates an example file to edit
freelance-invoice check invoice.toml    # shows the totals in your terminal
freelance-invoice build invoice.toml    # makes invoice.pdf
```

## The invoice file

```toml
number = "2026-001"
issue_date = 2026-12-11
due_days = 30            # or: due_date = 2027-01-15
currency = "USD"
tax_rate = 8.5           # percent, optional
discount = 50            # amount taken off before tax, optional
page_size = "Letter"     # "A4" (default) or "Letter"
payment_details = "Bank transfer to: ..."
notes = "Thank you for your business!"

[from]
name = "Sam Rivera Design"
address = ["12 Example Street", "Springfield"]
email = "hello@example.com"

[to]
name = "Corner Street Bakery"
address = ["48 Market Road", "Springfield"]

[[items]]
description = "Logo design"
quantity = 1
unit_price = 450

[[items]]
description = "Website updates (hours)"
quantity = 6
unit_price = 55
```

| Field | Required | Meaning |
|---|---|---|
| `number` | yes | Your invoice number |
| `issue_date` | no | Date written as `YYYY-MM-DD`; defaults to today |
| `due_days` / `due_date` | no | When payment is due; defaults to 30 days after issue |
| `currency` | no | Currency code shown before amounts; defaults to `USD` |
| `tax_rate` | no | Tax percentage applied after the discount |
| `discount` | no | Fixed amount taken off the subtotal |
| `page_size` | no | `A4` or `Letter` |
| `payment_details`, `notes` | no | Text printed at the bottom |
| `[from]`, `[to]` | yes | `name` (required), `address` (list of lines), `email` |
| `[[items]]` | yes, at least one | `description`, `unit_price`, `quantity` (defaults to 1) |

> **Note:** The built-in PDF font supports Western European letters (é, ñ, ü…) but not emoji or symbols
> like €. Write `EUR` instead for now. Adding full Unicode support would make a great contribution!

## Support the project ❤️

`freelance-invoice` is free and always will be. If it saves you time or money, you can help keep it going:

- ⭐ **Star the repo**, which helps other freelancers find it
- 💖 **[Sponsor me on GitHub](https://github.com/sponsors/Ryynno)**, or use the **Sponsor** button at the top of this page
- 🗣️ **Tell a friend** who still makes invoices in Word

## Contributing

Contributions of all sizes are welcome, including bug reports, ideas, docs fixes and code.
Read [CONTRIBUTING.md](CONTRIBUTING.md) to get started. New to open source? Look for issues labelled
[`good first issue`](https://github.com/Ryynno/freelance-invoice/labels/good%20first%20issue).

Everyone taking part is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

[MIT](LICENSE): free to use, change and share, including for commercial work.
