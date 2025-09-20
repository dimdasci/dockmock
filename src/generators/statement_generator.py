from datetime import date, timedelta
from pathlib import Path
from decimal import Decimal
from typing import Optional

from ..models.document_models import BankStatement
from ..rendering.pdf_renderer import PDFRenderer
from ..rendering.artifacts import ScanningArtifacts
from ..utils.fake_data import FakeDataGenerator


class StatementGenerator:
    def __init__(
        self, fake_data: FakeDataGenerator, with_artifacts: bool = False
    ) -> None:
        self.fake_data = fake_data
        self.with_artifacts = with_artifacts
        self.pdf_renderer = PDFRenderer(fake_data)
        self.artifacts: Optional[ScanningArtifacts] = None
        if with_artifacts:
            self.artifacts = ScanningArtifacts()

    def generate(self, filename: Path) -> BankStatement:
        """Generate a realistic bank statement and save it as PDF."""

        # Generate opening balance
        opening_balance = Decimal(
            str(round(self.fake_data.fake.random.uniform(5000, 50000), 2))
        )

        # Generate transactions
        transactions = self.fake_data.generate_transactions(
            count=self.fake_data.fake.random_int(min=15, max=25),
            opening_balance=opening_balance,
        )

        # Statement period (last 30 days)
        period_end = date.today()
        period_start = period_end - timedelta(days=30)

        # Generate bank statement
        statement = BankStatement(
            account_holder=self.fake_data.generate_company(),
            account_number=str(
                self.fake_data.fake.random_int(min=10000000, max=99999999)
            ),
            iban=self.fake_data.generate_iban(),
            bank_name=f"{self.fake_data.fake.company()} Bank",
            bank_address=self.fake_data.generate_address(),
            statement_date=date.today(),
            period_start=period_start,
            period_end=period_end,
            opening_balance=opening_balance,
            closing_balance=(
                transactions[-1].balance if transactions else opening_balance
            ),
            transactions=transactions,
            currency="EUR",
        )

        # Render to PDF
        self.pdf_renderer.render_bank_statement(statement, filename)

        # Apply scanning artifacts if requested
        if self.with_artifacts and self.artifacts is not None:
            self.artifacts.apply_artifacts(filename)

        return statement
