from pathlib import Path
from typing import List
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Flowable,
)
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER

from ..models.document_models import Invoice, BankStatement, TaxLetter


class PDFRenderer:
    def __init__(self) -> None:
        self.styles = getSampleStyleSheet()
        self.page_width, self.page_height = A4

    def render_invoice(self, invoice: Invoice, filename: Path) -> None:
        doc = SimpleDocTemplate(str(filename), pagesize=A4, topMargin=2 * cm)
        story: List[Flowable] = []

        # Header
        header_style = ParagraphStyle(
            "Header",
            parent=self.styles["Heading1"],
            fontSize=24,
            textColor=colors.darkblue,
            spaceAfter=0.5 * cm,
        )
        story.append(Paragraph("INVOICE", header_style))
        story.append(Spacer(1, 0.5 * cm))

        # Invoice details table
        invoice_data = [
            ["Invoice Number:", invoice.invoice_number],
            ["Invoice Date:", invoice.invoice_date.strftime("%d/%m/%Y")],
            ["Due Date:", invoice.due_date.strftime("%d/%m/%Y")],
            ["Payment Terms:", invoice.payment_terms],
        ]

        invoice_table = Table(invoice_data, colWidths=[4 * cm, 6 * cm])
        invoice_table.setStyle(
            TableStyle(
                [
                    ("ALIGN", (0, 0), (0, -1), "RIGHT"),
                    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 10),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ]
            )
        )

        story.append(invoice_table)
        story.append(Spacer(1, 1 * cm))

        # Company details
        supplier_data = [
            ["FROM:", "TO:"],
            [
                f"{invoice.supplier.name}\n{invoice.supplier.address.street}\n{invoice.supplier.address.city}, {invoice.supplier.address.postal_code}\n{invoice.supplier.address.country}\nVAT: {invoice.supplier.vat_number}",
                f"{invoice.customer.name}\n{invoice.customer.address.street}\n{invoice.customer.address.city}, {invoice.customer.address.postal_code}\n{invoice.customer.address.country}\nVAT: {invoice.customer.vat_number}",
            ],
        ]

        company_table = Table(supplier_data, colWidths=[9 * cm, 9 * cm])
        company_table.setStyle(
            TableStyle(
                [
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 10),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("GRID", (0, 0), (-1, -1), 1, colors.lightgrey),
                ]
            )
        )

        story.append(company_table)
        story.append(Spacer(1, 1 * cm))

        # Items table
        items_data = [["Description", "Quantity", "Unit Price", "VAT Rate", "Total"]]
        for item in invoice.items:
            items_data.append(
                [
                    item.description,
                    str(item.quantity),
                    f"€{item.unit_price:.2f}",
                    f"{item.vat_rate*100:.0f}%",
                    f"€{item.total:.2f}",
                ]
            )

        # Totals
        items_data.extend(
            [
                ["", "", "", "Subtotal:", f"€{invoice.subtotal:.2f}"],
                ["", "", "", "VAT Total:", f"€{invoice.vat_total:.2f}"],
                ["", "", "", "TOTAL:", f"€{invoice.total_amount:.2f}"],
            ]
        )

        items_table = Table(
            items_data, colWidths=[8 * cm, 2 * cm, 2.5 * cm, 2.5 * cm, 3 * cm]
        )
        items_table.setStyle(
            TableStyle(
                [
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
                    ("GRID", (0, 0), (-1, len(invoice.items)), 1, colors.black),
                    ("FONTSIZE", (0, 0), (-1, -1), 10),
                    ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
                    (
                        "FONTNAME",
                        (0, len(invoice.items) + 1),
                        (-1, -1),
                        "Helvetica-Bold",
                    ),
                    (
                        "BACKGROUND",
                        (3, len(invoice.items) + 3),
                        (-1, len(invoice.items) + 3),
                        colors.lightgrey,
                    ),
                ]
            )
        )

        story.append(items_table)

        doc.build(story)

    def render_bank_statement(self, statement: BankStatement, filename: Path) -> None:
        doc = SimpleDocTemplate(str(filename), pagesize=A4, topMargin=2 * cm)
        story: List[Flowable] = []

        # Header
        header_style = ParagraphStyle(
            "Header",
            parent=self.styles["Heading1"],
            fontSize=20,
            textColor=colors.darkblue,
            alignment=TA_CENTER,
            spaceAfter=0.5 * cm,
        )
        story.append(Paragraph(f"{statement.bank_name} - BANK STATEMENT", header_style))
        story.append(Spacer(1, 0.5 * cm))

        # Account details
        account_data = [
            ["Account Holder:", statement.account_holder.name],
            ["Account Number:", statement.account_number],
            ["IBAN:", statement.iban],
            [
                "Statement Period:",
                f"{statement.period_start.strftime('%d/%m/%Y')} - {statement.period_end.strftime('%d/%m/%Y')}",
            ],
            ["Opening Balance:", f"€{statement.opening_balance:.2f}"],
            ["Closing Balance:", f"€{statement.closing_balance:.2f}"],
        ]

        account_table = Table(account_data, colWidths=[4 * cm, 10 * cm])
        account_table.setStyle(
            TableStyle(
                [
                    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 10),
                    ("GRID", (0, 0), (-1, -1), 1, colors.lightgrey),
                ]
            )
        )

        story.append(account_table)
        story.append(Spacer(1, 1 * cm))

        # Transactions table
        trans_data = [["Date", "Description", "Amount", "Balance"]]
        for trans in statement.transactions:
            trans_data.append(
                [
                    trans.date.strftime("%d/%m/%Y"),
                    trans.description,
                    f"€{trans.amount:.2f}",
                    f"€{trans.balance:.2f}",
                ]
            )

        trans_table = Table(trans_data, colWidths=[3 * cm, 8 * cm, 3 * cm, 3 * cm])
        trans_table.setStyle(
            TableStyle(
                [
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
                    ("GRID", (0, 0), (-1, -1), 1, colors.black),
                    ("FONTSIZE", (0, 0), (-1, -1), 9),
                    ("ALIGN", (2, 1), (-1, -1), "RIGHT"),
                ]
            )
        )

        story.append(trans_table)
        doc.build(story)

    def render_tax_letter(self, letter: TaxLetter, filename: Path) -> None:
        doc = SimpleDocTemplate(str(filename), pagesize=A4, topMargin=2 * cm)
        story: List[Flowable] = []

        # Official header
        header_style = ParagraphStyle(
            "Header",
            parent=self.styles["Heading1"],
            fontSize=18,
            textColor=colors.darkred,
            alignment=TA_CENTER,
            spaceAfter=1 * cm,
        )
        story.append(Paragraph(f"{letter.tax_authority.name}", header_style))

        # Authority address
        authority_text = f"{letter.tax_authority.address.street}<br/>{letter.tax_authority.address.city}, {letter.tax_authority.address.postal_code}<br/>{letter.tax_authority.address.country}"
        story.append(Paragraph(authority_text, self.styles["Normal"]))
        story.append(Spacer(1, 1 * cm))

        # Letter details
        details_data = [
            ["Reference:", letter.reference_number],
            ["Date:", letter.letter_date.strftime("%d/%m/%Y")],
            ["Subject:", letter.subject],
        ]

        if letter.due_date:
            details_data.append(["Due Date:", letter.due_date.strftime("%d/%m/%Y")])
        if letter.amount_due:
            details_data.append(["Amount Due:", f"€{letter.amount_due:.2f}"])

        details_table = Table(details_data, colWidths=[3 * cm, 10 * cm])
        details_table.setStyle(
            TableStyle(
                [
                    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 10),
                ]
            )
        )

        story.append(details_table)
        story.append(Spacer(1, 1 * cm))

        # Taxpayer details
        taxpayer_style = ParagraphStyle(
            "Taxpayer", parent=self.styles["Normal"], fontSize=10, leftIndent=1 * cm
        )

        story.append(Paragraph(f"To: {letter.taxpayer.name}", taxpayer_style))
        story.append(Paragraph(f"{letter.taxpayer.address.street}", taxpayer_style))
        story.append(
            Paragraph(
                f"{letter.taxpayer.address.city}, {letter.taxpayer.address.postal_code}",
                taxpayer_style,
            )
        )
        story.append(Paragraph(f"{letter.taxpayer.address.country}", taxpayer_style))
        story.append(Spacer(1, 1 * cm))

        # Letter content
        content_style = ParagraphStyle(
            "Content",
            parent=self.styles["Normal"],
            fontSize=11,
            spaceAfter=0.5 * cm,
            alignment=TA_LEFT,
        )

        story.append(Paragraph("Dear Sir/Madam,", content_style))
        story.append(Paragraph(letter.content, content_style))
        story.append(Spacer(1, 1 * cm))

        # Signature
        story.append(Paragraph("Yours sincerely,", content_style))
        story.append(Spacer(1, 0.5 * cm))
        story.append(Paragraph("Tax Authority Officer", content_style))

        doc.build(story)
