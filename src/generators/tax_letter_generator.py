from datetime import date, timedelta
from pathlib import Path
from decimal import Decimal
import random
from typing import Optional

from ..models.document_models import TaxLetter, Company, Address
from ..rendering.pdf_renderer import PDFRenderer
from ..rendering.artifacts import ScanningArtifacts
from ..utils.fake_data import FakeDataGenerator


class TaxLetterGenerator:
    def __init__(
        self, fake_data: FakeDataGenerator, with_artifacts: bool = False
    ) -> None:
        self.fake_data = fake_data
        self.with_artifacts = with_artifacts
        self.pdf_renderer = PDFRenderer()
        self.artifacts: Optional[ScanningArtifacts] = None
        if with_artifacts:
            self.artifacts = ScanningArtifacts()

    def _generate_tax_authority(self) -> Company:
        """Generate a tax authority company."""
        if self.fake_data.language == "de":
            name = "Bundesministerium der Finanzen"
            country = "Germany"
        elif self.fake_data.language == "fr":
            name = "Direction Générale des Finances Publiques"
            country = "France"
        else:
            name = "HM Revenue & Customs"
            country = "United Kingdom"

        return Company(
            name=name,
            address=Address(
                street=self.fake_data.fake.street_address(),
                city=self.fake_data.fake.city(),
                postal_code=self.fake_data.fake.postcode(),
                country=country,
            ),
            vat_number="",  # Tax authorities don't have VAT numbers
            phone=self.fake_data.fake.phone_number(),
            email=f"info@tax.{country.lower().replace(' ', '')}.gov",
        )

    def _generate_subject(self) -> str:
        """Generate a realistic tax letter subject."""
        subjects = [
            "VAT Return Filing Requirement",
            "Corporate Tax Assessment Notice",
            "Business Registration Update Required",
            "Tax Audit Notification",
            "Payment Reminder - Outstanding Tax Liability",
            "Annual Tax Return Submission Deadline",
            "Request for Additional Documentation",
        ]
        return random.choice(subjects)

    def generate(self, filename: Path) -> TaxLetter:
        """Generate a realistic tax letter and save it as PDF."""

        # Determine if this letter has an amount due
        has_amount = random.random() < 0.6  # 60% chance
        amount_due = None
        due_date = None

        if has_amount:
            amount_due = Decimal(str(round(random.uniform(500, 15000), 2)))
            due_date = date.today() + timedelta(days=random.randint(14, 45))

        # Generate tax letter
        subject = self._generate_subject()
        letter = TaxLetter(
            reference_number=self.fake_data.generate_reference_number(),
            letter_date=date.today() - timedelta(days=random.randint(1, 7)),
            tax_authority=self._generate_tax_authority(),
            taxpayer=self.fake_data.generate_company(),
            subject=subject,
            content=self.fake_data.generate_tax_content(subject),
            due_date=due_date,
            amount_due=amount_due,
            currency="EUR",
        )

        # Render to PDF
        self.pdf_renderer.render_tax_letter(letter, filename)

        # Apply scanning artifacts if requested
        if self.with_artifacts and self.artifacts is not None:
            self.artifacts.apply_artifacts(filename)

        return letter
