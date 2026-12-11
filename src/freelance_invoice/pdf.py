"""Draw an Invoice as a PDF using the fpdf2 library."""

from __future__ import annotations

from decimal import Decimal
from itertools import zip_longest
from pathlib import Path

from fpdf import FPDF, FontFace
from fpdf.errors import FPDFUnicodeEncodingException

from .model import Invoice, InvoiceError, format_money

ACCENT = (37, 99, 235)  # blue
MUTED = (100, 100, 100)  # grey
BLACK = (20, 20, 20)
FONT = "Helvetica"


def _quantity(q: Decimal) -> str:
    """6 -> '6', 1.50 -> '1.5'."""
    return f"{q.normalize():f}"


def render_pdf(invoice: Invoice, output: str | Path) -> None:
    """Write the invoice to a PDF file."""
    pdf = FPDF(format=invoice.page_size)
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.set_title(f"Invoice {invoice.number}")
    pdf.set_author(invoice.sender.name)
    pdf.add_page()
    try:
        _draw(pdf, invoice)
    except FPDFUnicodeEncodingException as err:
        raise InvoiceError(
            "the invoice contains a character the built-in PDF font can't show "
            "(for example an emoji or a symbol like €). Replace it, e.g. write EUR instead of €."
        ) from err
    pdf.output(str(output))


def _draw(pdf: FPDF, inv: Invoice) -> None:
    half = pdf.epw / 2  # epw = usable page width inside the margins

    # Header: sender's name on the left, the word INVOICE on the right.
    pdf.set_font(FONT, "B", 16)
    pdf.set_text_color(*BLACK)
    pdf.cell(half, 12, inv.sender.name)
    pdf.set_font(FONT, "B", 26)
    pdf.set_text_color(*ACCENT)
    pdf.cell(half, 12, "INVOICE", align="R", new_x="LMARGIN", new_y="NEXT")

    # Sender's address on the left, invoice number and dates on the right.
    details = [
        f"Invoice #  {inv.number}",
        f"Issued  {inv.issue_date:%d %b %Y}",
        f"Due  {inv.due_date:%d %b %Y}",
    ]
    pdf.set_font(FONT, size=10)
    pdf.set_text_color(*MUTED)
    for left, right in zip_longest(inv.sender.lines(), details, fillvalue=""):
        pdf.cell(half, 5, left)
        pdf.cell(half, 5, right, align="R", new_x="LMARGIN", new_y="NEXT")

    # Who the invoice is for.
    pdf.ln(10)
    pdf.set_font(FONT, "B", 9)
    pdf.cell(0, 5, "BILL TO", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font(FONT, "B", 12)
    pdf.set_text_color(*BLACK)
    pdf.cell(0, 6, inv.client.name, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font(FONT, size=10)
    pdf.set_text_color(*MUTED)
    for line in inv.client.lines():
        pdf.cell(0, 5, line, new_x="LMARGIN", new_y="NEXT")

    # The table of line items.
    pdf.ln(8)
    pdf.set_font(FONT, size=10)
    pdf.set_text_color(*BLACK)
    with pdf.table(
        col_widths=(52, 10, 19, 19),
        text_align=("LEFT", "RIGHT", "RIGHT", "RIGHT"),
        headings_style=FontFace(emphasis="BOLD", color=(255, 255, 255), fill_color=ACCENT),
        borders_layout="HORIZONTAL_LINES",
        line_height=7,
    ) as table:
        table.row(["Description", "Qty", "Unit price", "Amount"])
        for item in inv.items:
            table.row(
                [
                    item.description,
                    _quantity(item.quantity),
                    format_money(item.unit_price, inv.currency),
                    format_money(item.amount, inv.currency),
                ]
            )

    # Totals, lined up on the right.
    pdf.ln(4)

    def total_row(label: str, value: str, big: bool = False) -> None:
        pdf.set_x(pdf.l_margin + half)
        pdf.set_font(FONT, "B" if big else "", 12 if big else 10)
        pdf.set_text_color(*(BLACK if big else MUTED))
        pdf.cell(half / 2, 7 if big else 6, label)
        pdf.set_text_color(*BLACK)
        pdf.cell(half / 2, 7 if big else 6, value, align="R", new_x="LMARGIN", new_y="NEXT")

    total_row("Subtotal", format_money(inv.subtotal, inv.currency))
    if inv.discount:
        total_row("Discount", "- " + format_money(inv.discount, inv.currency))
    if inv.tax_rate:
        total_row(f"Tax ({_quantity(inv.tax_rate)}%)", format_money(inv.tax, inv.currency))
    pdf.set_draw_color(*ACCENT)
    pdf.line(pdf.l_margin + half, pdf.get_y() + 1, pdf.l_margin + pdf.epw, pdf.get_y() + 1)
    pdf.ln(2)
    total_row("Total due", format_money(inv.total, inv.currency), big=True)

    # Optional sections at the bottom.
    for heading, text in (("PAYMENT DETAILS", inv.payment_details), ("NOTES", inv.notes)):
        if text:
            pdf.ln(8)
            pdf.set_font(FONT, "B", 9)
            pdf.set_text_color(*MUTED)
            pdf.cell(0, 5, heading, new_x="LMARGIN", new_y="NEXT")
            pdf.set_font(FONT, size=10)
            pdf.set_text_color(*BLACK)
            pdf.multi_cell(0, 5, text)
