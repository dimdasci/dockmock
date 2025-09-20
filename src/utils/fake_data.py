import json
import random
import string
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
from typing import Any, Dict, List, Optional, cast
from faker import Faker

from ..models.document_models import Address, Company, InvoiceItem, Transaction


class FakeDataGenerator:
    def __init__(self, language: str = "en"):
        if language == "de":
            self.fake = Faker("de_DE")
        elif language == "fr":
            self.fake = Faker("fr_FR")
        else:
            self.fake = Faker("en_GB")  # UK for European feel

        self.language = language
        self.templates = self._load_language_templates(language)

    def _load_language_templates(self, language: str) -> Dict[str, Any]:
        """Load language-specific templates from JSON files."""
        locales_dir = Path(__file__).parent.parent / "locales"
        template_file = locales_dir / f"{language}.json"

        if not template_file.exists():
            # Fallback to English if language file doesn't exist
            template_file = locales_dir / "en.json"

        with open(template_file, "r", encoding="utf-8") as f:
            return cast(Dict[str, Any], json.load(f))

    def generate_address(self) -> Address:
        return Address(
            street=self.fake.street_address(),
            city=self.fake.city(),
            postal_code=self.fake.postcode(),
            country=self.fake.country(),
        )

    def generate_vat_number(self) -> str:
        if self.language == "de":
            return f"DE{random.randint(100000000, 999999999)}"
        elif self.language == "fr":
            return f"FR{random.randint(10000000000, 99999999999)}"
        else:
            return f"GB{random.randint(100000000, 999999999)}"

    def generate_iban(self) -> str:
        if self.language == "de":
            country_code = "DE"
            bank_code = f"{random.randint(10000000, 99999999):08d}"
            account = f"{random.randint(1000000000, 9999999999):010d}"
        elif self.language == "fr":
            country_code = "FR"
            bank_code = f"{random.randint(10000000000, 99999999999):011d}"
            account = f"{random.randint(10000000000, 99999999999):011d}"
        else:
            country_code = "GB"
            bank_code = f"{random.randint(100000, 999999):06d}"
            account = f"{random.randint(10000000, 99999999):08d}"

        check_digits = random.randint(10, 99)
        return f"{country_code}{check_digits}{bank_code}{account}"

    def generate_company(self) -> Company:
        return Company(
            name=self.fake.company(),
            address=self.generate_address(),
            vat_number=self.generate_vat_number(),
            phone=self.fake.phone_number(),
            email=self.fake.company_email(),
            website=self.fake.url(),
        )

    def generate_invoice_number(self) -> str:
        year = date.today().year
        number = random.randint(1000, 9999)
        return f"INV-{year}-{number}"

    def generate_reference_number(self) -> str:
        return f"REF-{''.join(random.choices(string.ascii_uppercase + string.digits, k=8))}"

    def generate_invoice_items(self, count: Optional[int] = None) -> List[InvoiceItem]:
        if count is None:
            count = random.randint(1, 8)

        items = []
        services = self.templates.get("invoice_services", [])

        for _ in range(count):
            item = InvoiceItem(
                description=random.choice(services),
                quantity=Decimal(str(random.randint(1, 100))),
                unit_price=Decimal(str(round(random.uniform(50, 500), 2))),
                vat_rate=Decimal("0.21"),  # Standard EU VAT rate
            )
            items.append(item)

        return items

    def generate_transactions(
        self, count: Optional[int] = None, opening_balance: Optional[Decimal] = None
    ) -> List[Transaction]:
        if count is None:
            count = random.randint(10, 30)

        if opening_balance is None:
            opening_balance = Decimal(str(round(random.uniform(1000, 50000), 2)))

        transactions = []
        current_balance = opening_balance
        start_date = date.today() - timedelta(days=30)

        transaction_types = self.templates.get("transaction_types", [])

        for i in range(count):
            transaction_date = start_date + timedelta(days=i)

            # Mix of incoming and outgoing payments
            if random.random() < 0.4:  # 40% incoming
                amount = Decimal(str(round(random.uniform(100, 5000), 2)))
            else:  # 60% outgoing
                amount = -Decimal(str(round(random.uniform(50, 2000), 2)))

            current_balance += amount

            transaction = Transaction(
                date=transaction_date,
                description=random.choice(transaction_types),
                amount=amount,
                balance=current_balance,
                reference=self.generate_reference_number(),
            )
            transactions.append(transaction)

        return transactions

    def generate_tax_content(self, subject: str) -> str:
        """Generate tax letter content that matches the subject."""
        content_templates = self.templates.get("tax_content", {})

        # Get templates for the specific subject, or default templates if subject not found
        if subject in content_templates:
            templates = content_templates[subject]
        else:
            # Fallback templates if subject not found
            templates = [
                "We are writing to inform you about your tax obligations for the current period. Please review the attached documents and ensure all requirements are met.",
                "Following our review of your tax affairs, we require your attention to the matters outlined in this correspondence.",
                "Please contact our office to discuss the tax matters relating to your business. We are available to assist with any queries you may have.",
            ]

        return cast(str, random.choice(templates))

    def generate_tax_subject(self) -> str:
        """Generate a realistic tax letter subject."""
        subjects = self.templates.get("tax_subjects", [])
        if not subjects:
            # Fallback subjects if not found in templates
            subjects = [
                "VAT Return Filing Requirement",
                "Corporate Tax Assessment Notice",
                "Business Registration Update Required",
                "Tax Audit Notification",
                "Payment Reminder - Outstanding Tax Liability",
                "Annual Tax Return Submission Deadline",
                "Request for Additional Documentation",
            ]
        return cast(str, random.choice(subjects))

    def get_field_labels(self, document_type: str) -> Dict[str, str]:
        """Get localized field labels for a specific document type."""
        field_labels = self.templates.get("field_labels", {})
        return cast(Dict[str, str], field_labels.get(document_type, {}))
