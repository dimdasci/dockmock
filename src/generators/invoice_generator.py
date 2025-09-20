from datetime import date, timedelta
from pathlib import Path
from typing import Optional

from ..models.document_models import Invoice
from ..rendering.pdf_renderer import PDFRenderer
from ..rendering.artifacts import ScanningArtifacts
from ..utils.fake_data import FakeDataGenerator


class InvoiceGenerator:
    def __init__(
        self, fake_data: FakeDataGenerator, with_artifacts: bool = False
    ) -> None:
        self.fake_data = fake_data
        self.with_artifacts = with_artifacts
        self.pdf_renderer = PDFRenderer(fake_data)
        self.artifacts: Optional[ScanningArtifacts] = None
        if with_artifacts:
            self.artifacts = ScanningArtifacts()

    def generate(self, filename: Path) -> Invoice:
        """Generate a realistic invoice and save it as PDF."""

        # Generate invoice data
        invoice = Invoice(
            invoice_number=self.fake_data.generate_invoice_number(),
            invoice_date=date.today()
            - timedelta(days=self.fake_data.fake.random_int(min=1, max=30)),
            due_date=date.today() + timedelta(days=30),
            supplier=self.fake_data.generate_company(),
            customer=self.fake_data.generate_company(),
            items=self.fake_data.generate_invoice_items(),
            payment_terms="30 days",
            currency="EUR",
        )

        # Render to PDF
        self.pdf_renderer.render_invoice(invoice, filename)

        # Apply scanning artifacts if requested
        if self.with_artifacts and self.artifacts is not None:
            self.artifacts.apply_artifacts(filename)

        return invoice
