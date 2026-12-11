"""The command line: `freelance-invoice new`, `check` and `build`."""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

from . import __version__
from .model import InvoiceError, format_money, load_invoice

EXAMPLE = """\
# An invoice for freelance-invoice. Edit the values, then run:
#   freelance-invoice build invoice.toml
# Lines starting with # are comments and are ignored.

number = "2026-001"
issue_date = {today}
due_days = 30            # or write a date instead: due_date = 2027-01-15
currency = "USD"
tax_rate = 0             # a percentage, e.g. 8.5
discount = 0             # an amount taken off before tax
page_size = "A4"         # or "Letter"

payment_details = \"\"\"
Bank transfer to: Sam Rivera
Account: 0000 0000 0000
Please include the invoice number as the reference.\"\"\"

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
"""


def example_invoice() -> str:
    return EXAMPLE.replace("{today}", date.today().isoformat())


def cmd_new(args: argparse.Namespace) -> int:
    path = Path(args.path)
    if path.exists() and not args.force:
        print(f"{path} already exists. Use --force to overwrite it.", file=sys.stderr)
        return 1
    path.write_text(example_invoice(), encoding="utf-8")
    print(f"Created {path}. Edit it, then run: freelance-invoice build {path}")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    inv = load_invoice(args.file)
    cur = inv.currency
    print(f"Invoice {inv.number} for {inv.client.name}, due {inv.due_date:%d %b %Y}")
    for item in inv.items:
        print(f"  {item.description:<40} {format_money(item.amount, cur):>16}")
    print(f"  {'Subtotal':<40} {format_money(inv.subtotal, cur):>16}")
    if inv.discount:
        print(f"  {'Discount':<40} {'-' + format_money(inv.discount, cur):>16}")
    if inv.tax_rate:
        print(f"  {'Tax':<40} {format_money(inv.tax, cur):>16}")
    print(f"  {'Total due':<40} {format_money(inv.total, cur):>16}")
    return 0


def cmd_build(args: argparse.Namespace) -> int:
    from .pdf import render_pdf  # imported here so `check` works even without fpdf2

    inv = load_invoice(args.file)
    output = Path(args.output) if args.output else Path(args.file).with_suffix(".pdf")
    render_pdf(inv, output)
    print(f"Saved {output} (total due {format_money(inv.total, inv.currency)})")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="freelance-invoice",
        description="Turn a simple text file into a professional PDF invoice.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("new", help="create an example invoice file to edit")
    p.add_argument("path", nargs="?", default="invoice.toml", help="where to save it (default: invoice.toml)")
    p.add_argument("--force", action="store_true", help="overwrite the file if it already exists")
    p.set_defaults(func=cmd_new)

    p = sub.add_parser("check", help="check an invoice file and print its totals")
    p.add_argument("file", help="the invoice .toml file")
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("build", help="make a PDF from an invoice file")
    p.add_argument("file", help="the invoice .toml file")
    p.add_argument("-o", "--output", help="where to save the PDF (default: same name, .pdf)")
    p.set_defaults(func=cmd_build)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except InvoiceError as err:
        print(f"error: {err}", file=sys.stderr)
        return 1
