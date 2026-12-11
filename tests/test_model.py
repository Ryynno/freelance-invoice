from datetime import date
from decimal import Decimal

import pytest

from freelance_invoice.model import InvoiceError, format_money, parse_invoice


def make(**changes):
    """A small valid invoice; pass keyword arguments to change parts of it."""
    data = {
        "number": "2026-001",
        "issue_date": date(2026, 12, 1),
        "from": {"name": "Sam Rivera Design"},
        "to": {"name": "Corner Street Bakery"},
        "items": [
            {"description": "Logo design", "quantity": 1, "unit_price": 450},
            {"description": "Website updates", "quantity": 6, "unit_price": 55},
        ],
    }
    data.update(changes)
    return data


def test_totals_without_tax():
    inv = parse_invoice(make())
    assert inv.subtotal == Decimal("780.00")
    assert inv.tax == 0
    assert inv.total == Decimal("780.00")


def test_discount_comes_off_before_tax():
    inv = parse_invoice(make(tax_rate=10, discount=80))
    assert inv.taxable == Decimal("700.00")
    assert inv.tax == Decimal("70.00")
    assert inv.total == Decimal("770.00")


def test_rounds_half_cents_up():
    inv = parse_invoice(make(items=[{"description": "x", "quantity": 3, "unit_price": 0.335}]))
    assert inv.total == Decimal("1.01")


def test_decimal_quantities_are_exact():
    inv = parse_invoice(make(items=[{"description": "x", "quantity": 0.1, "unit_price": 3}]))
    assert inv.total == Decimal("0.30")


def test_quantity_defaults_to_one():
    inv = parse_invoice(make(items=[{"description": "x", "unit_price": 20}]))
    assert inv.total == Decimal("20.00")


def test_due_date_defaults_to_30_days():
    assert parse_invoice(make()).due_date == date(2026, 12, 31)


def test_due_days():
    assert parse_invoice(make(due_days=14)).due_date == date(2026, 12, 15)


def test_dates_can_be_text():
    inv = parse_invoice(make(issue_date="2026-12-01", due_date="2026-12-20"))
    assert inv.due_date == date(2026, 12, 20)


def test_page_size_ignores_case():
    assert parse_invoice(make(page_size="letter")).page_size == "Letter"


def test_format_money():
    assert format_money(Decimal("1234.5"), "USD") == "USD 1,234.50"


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"number": ""}, "'number' is required"),
        ({"items": []}, "at least one [[items]]"),
        ({"to": None}, "[to] section is missing"),
        ({"items": [{"description": "x", "unit_price": -5}]}, "can't be negative"),
        ({"items": [{"description": "x", "unit_price": "lots"}]}, "must be a number"),
        ({"items": [{"unit_price": 5}]}, "'description' is required"),
        ({"discount": 1000}, "bigger than the subtotal"),
        ({"due_date": date(2026, 11, 1)}, "before 'issue_date'"),
        ({"due_days": 1.5}, "whole number"),
        ({"issue_date": "next tuesday"}, "must be a date"),
        ({"page_size": "A3"}, "'page_size'"),
    ],
)
def test_helpful_errors(changes, message):
    with pytest.raises(InvoiceError) as err:
        parse_invoice(make(**changes))
    assert message in str(err.value)
