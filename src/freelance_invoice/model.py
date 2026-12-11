"""Read an invoice file and work out the money.

This module uses only the Python standard library, so it is quick to test.
Money is handled with Decimal (never float) so that 0.1 + 0.2 is exactly 0.3.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path
from typing import Any

CENT = Decimal("0.01")
PAGE_SIZES = {"a4": "A4", "letter": "Letter"}


class InvoiceError(ValueError):
    """Raised when an invoice file is missing something or has a bad value."""


def money(value: Decimal) -> Decimal:
    """Round to whole cents the way people expect (1.005 -> 1.01)."""
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def format_money(value: Decimal, currency: str) -> str:
    """Format an amount like 'USD 1,234.50'."""
    return f"{currency} {money(value):,.2f}"


@dataclass
class Party:
    """The person or business sending or receiving the invoice."""

    name: str
    address: list[str] = field(default_factory=list)
    email: str = ""

    def lines(self) -> list[str]:
        """Address lines followed by the email, ready to print."""
        return [*self.address, *([self.email] if self.email else [])]


@dataclass
class LineItem:
    """One row of the invoice: what you did, how much, at what price."""

    description: str
    quantity: Decimal
    unit_price: Decimal

    @property
    def amount(self) -> Decimal:
        return money(self.quantity * self.unit_price)


@dataclass
class Invoice:
    number: str
    issue_date: date
    due_date: date
    sender: Party
    client: Party
    items: list[LineItem]
    currency: str = "USD"
    tax_rate: Decimal = Decimal(0)  # a percentage: 8.5 means 8.5%
    discount: Decimal = Decimal(0)  # a fixed amount taken off before tax
    notes: str = ""
    payment_details: str = ""
    page_size: str = "A4"

    @property
    def subtotal(self) -> Decimal:
        return sum((item.amount for item in self.items), Decimal("0.00"))

    @property
    def taxable(self) -> Decimal:
        return self.subtotal - self.discount

    @property
    def tax(self) -> Decimal:
        return money(self.taxable * self.tax_rate / 100)

    @property
    def total(self) -> Decimal:
        return self.taxable + self.tax


# --- Reading values out of the file, with friendly error messages ---------


def _text(data: dict, key: str, where: str, *, required: bool = True, default: str = "") -> str:
    value = data.get(key)
    if value is None:
        if required:
            raise InvoiceError(f"{where}: '{key}' is required")
        return default
    if not isinstance(value, str):
        raise InvoiceError(f"{where}: '{key}' must be text in quotes, like {key} = \"...\"")
    value = value.strip()
    if required and not value:
        raise InvoiceError(f"{where}: '{key}' can't be empty")
    return value or default


def _number(data: dict, key: str, where: str, *, default: Any = None) -> Decimal:
    value = data.get(key, default)
    if value is None:
        raise InvoiceError(f"{where}: '{key}' is required")
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise InvoiceError(f"{where}: '{key}' must be a number")
    try:
        number = Decimal(str(value))  # str() first, so 0.1 stays exactly 0.1
    except InvalidOperation:
        raise InvoiceError(f"{where}: '{key}' must be a number, got {value!r}") from None
    if not number.is_finite():
        raise InvoiceError(f"{where}: '{key}' must be a normal number, got {value!r}")
    if number < 0:
        raise InvoiceError(f"{where}: '{key}' can't be negative")
    return number


def _date(value: Any, where: str, key: str) -> date:
    if isinstance(value, datetime):  # check first: a datetime is also a date
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError:
            pass
    raise InvoiceError(f"{where}: '{key}' must be a date like 2026-12-31")


def _party(data: dict, key: str) -> Party:
    section = data.get(key)
    where = f"[{key}]"
    if not isinstance(section, dict):
        raise InvoiceError(f"the {where} section is missing")
    address = section.get("address", [])
    if isinstance(address, str):
        address = [address]
    if not isinstance(address, list) or not all(isinstance(line, str) for line in address):
        raise InvoiceError(f'{where}: \'address\' must be a list of lines, like ["1 Main St", "Springfield"]')
    return Party(
        name=_text(section, "name", where),
        address=address,
        email=_text(section, "email", where, required=False),
    )


def parse_invoice(data: dict) -> Invoice:
    """Turn the dictionary read from a TOML file into a checked Invoice."""
    where = "invoice"

    number = data.get("number")
    if isinstance(number, bool) or not isinstance(number, (str, int)) or not str(number).strip():
        raise InvoiceError('invoice: \'number\' is required, like number = "2026-001"')

    issue_date = _date(data.get("issue_date", date.today()), where, "issue_date")
    if "due_date" in data:
        due_date = _date(data["due_date"], where, "due_date")
    else:
        due_days = _number(data, "due_days", where, default=30)
        if due_days != due_days.to_integral_value():
            raise InvoiceError("invoice: 'due_days' must be a whole number")
        due_date = issue_date + timedelta(days=int(due_days))
    if due_date < issue_date:
        raise InvoiceError("invoice: 'due_date' is before 'issue_date'")

    raw_items = data.get("items")
    if not isinstance(raw_items, list) or not raw_items:
        raise InvoiceError("invoice: add at least one [[items]] entry")
    items = []
    for n, raw in enumerate(raw_items, start=1):
        item_where = f"item {n}"
        if not isinstance(raw, dict):
            raise InvoiceError(f"{item_where}: write items as [[items]] sections")
        items.append(
            LineItem(
                description=_text(raw, "description", item_where),
                quantity=_number(raw, "quantity", item_where, default=1),
                unit_price=_number(raw, "unit_price", item_where),
            )
        )

    page_size = _text(data, "page_size", where, required=False, default="A4")
    if page_size.lower() not in PAGE_SIZES:
        raise InvoiceError("invoice: 'page_size' must be \"A4\" or \"Letter\"")

    invoice = Invoice(
        number=str(number).strip(),
        issue_date=issue_date,
        due_date=due_date,
        sender=_party(data, "from"),
        client=_party(data, "to"),
        items=items,
        currency=_text(data, "currency", where, required=False, default="USD"),
        tax_rate=_number(data, "tax_rate", where, default=0),
        discount=money(_number(data, "discount", where, default=0)),
        notes=_text(data, "notes", where, required=False),
        payment_details=_text(data, "payment_details", where, required=False),
        page_size=PAGE_SIZES[page_size.lower()],
    )
    if invoice.discount > invoice.subtotal:
        raise InvoiceError("invoice: 'discount' is bigger than the subtotal")
    return invoice


def load_invoice(path: str | Path) -> Invoice:
    """Read and check an invoice file."""
    path = Path(path)
    try:
        # "utf-8-sig" also accepts files saved with a byte-order mark,
        # which some Windows editors (and PowerShell 5) add.
        data = tomllib.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        raise InvoiceError(f"can't find the file {path}") from None
    except UnicodeDecodeError:
        raise InvoiceError(f"{path} isn't a UTF-8 text file. Save it as UTF-8 and try again") from None
    except tomllib.TOMLDecodeError as err:
        raise InvoiceError(f"{path} has a formatting mistake: {err}") from None
    return parse_invoice(data)
