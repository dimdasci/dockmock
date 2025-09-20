import random
import string
from datetime import date, timedelta
from decimal import Decimal
from typing import List, Optional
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
        services = [
            "Professional consulting services",
            "Software development",
            "Project management",
            "Technical support",
            "Training services",
            "Maintenance contract",
            "Design services",
            "Data analysis",
            "System integration",
            "Quality assurance",
            "Web development services",
            "Database administration",
            "Cloud infrastructure setup",
            "Security audit",
            "Performance optimization",
            "Code review and refactoring",
            "API development",
            "Mobile app development",
            "DevOps implementation",
            "Business process automation",
            "Digital marketing consultation",
            "SEO optimization services",
            "Content management system",
            "E-commerce platform setup",
            "Payment system integration",
            "Third-party software licensing",
            "Hardware procurement",
            "Network infrastructure",
            "Backup and recovery services",
            "Compliance assessment",
            "Risk management consultation",
            "Financial analysis",
            "Legal advisory services",
            "Translation services",
            "Document preparation",
            "Administrative services",
            "Office supplies",
            "Travel expenses",
            "Conference attendance",
            "Equipment rental",
        ]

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

        transaction_types = [
            "Payment received from customer",
            "Supplier payment",
            "Bank charges",
            "Interest received",
            "Salary payment",
            "Rent payment",
            "Utility payment",
            "Insurance payment",
            "Tax payment",
            "Equipment purchase",
            "Invoice payment - INV-2024-1234",
            "Wire transfer received",
            "Direct debit collection",
            "Standing order payment",
            "Credit card processing fee",
            "Foreign exchange fee",
            "Overdraft interest charge",
            "Deposit interest credited",
            "Investment dividend",
            "Loan repayment",
            "Equipment lease payment",
            "Software subscription",
            "Professional services fee",
            "Marketing expenses",
            "Travel reimbursement",
            "Office rent - monthly",
            "Telecommunications bill",
            "Internet service payment",
            "Electricity bill payment",
            "Gas bill payment",
            "Water bill payment",
            "Business insurance premium",
            "Vehicle insurance",
            "Public liability insurance",
            "VAT payment to HMRC",
            "Corporation tax payment",
            "PAYE/NI contributions",
            "Pension contributions",
            "Office supplies purchase",
            "Computer equipment",
            "Furniture and fixtures",
            "Vehicle maintenance",
            "Fuel expenses",
            "Parking fees",
            "Conference registration",
            "Training course fees",
            "Legal services",
            "Accounting services",
            "Consulting fees",
            "Refund to customer",
            "Returned payment",
            "Chargeback reversal",
        ]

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

        # Define subject-content pairs for coherent generation
        content_templates = {
            "VAT Return Filing Requirement": [
                "We are writing to remind you that your VAT return for the quarter ending {date} is due for submission. Please ensure you submit your return and any payment due by the deadline to avoid penalties.",
                "This notice concerns your VAT registration number {vat_num}. Your quarterly VAT return is overdue. Please submit immediately to avoid further action.",
                "We have not received your VAT return for the current period. Please complete and submit your return using our online portal or by post within 7 days.",
            ],
            "Corporate Tax Assessment Notice": [
                "Following our assessment of your corporation tax return, we have calculated additional tax due of €{amount}. Please review the enclosed computation and contact us if you have any queries.",
                "We have completed our review of your corporate tax affairs for the year ending {date}. The assessment shows tax due of €{amount}. Payment is required within 30 days.",
                "This assessment notice details the corporation tax liability for your company. If you disagree with this assessment, you have 30 days to appeal.",
            ],
            "Business Registration Update Required": [
                "We need to update our records regarding your business details. Please complete the enclosed form and return it within 28 days to maintain your tax registration status.",
                "Your business registration information appears to be outdated. To ensure compliance with tax regulations, please provide updated company details including any changes to directors or registered address.",
                "As part of our regular review process, we require confirmation of your current business activities and contact information. Please complete and return the attached form.",
            ],
            "Tax Audit Notification": [
                "We are conducting a compliance review of your tax affairs for the periods {date_range}. Please prepare the requested documentation and records for examination by our appointed officer.",
                "This letter formally notifies you that your business has been selected for a tax audit. We will contact you within 14 days to arrange a suitable appointment to review your records.",
                "Following our risk assessment, we will be conducting an audit of your tax returns. Please ensure all relevant books and records are available for inspection.",
            ],
            "Payment Reminder - Outstanding Tax Liability": [
                "Our records show an outstanding balance of €{amount} on your tax account. This amount is now overdue and immediate payment is required to avoid further enforcement action.",
                "This is a final reminder regarding your unpaid tax bill of €{amount}. If payment is not received within 7 days, we will commence recovery proceedings.",
                "You have an overdue tax payment of €{amount}. Please pay immediately to avoid additional penalties and interest charges. Payment can be made online or by bank transfer.",
            ],
            "Annual Tax Return Submission Deadline": [
                "We remind you that your annual tax return must be submitted by {deadline}. Failure to file on time will result in automatic penalties being applied to your account.",
                "The deadline for submitting your annual self-assessment return is approaching. Please ensure you complete and file your return by {deadline} to avoid late filing penalties.",
                "This is your annual reminder to submit your tax return. The filing deadline is {deadline}. You can complete your return online using our secure portal.",
            ],
            "Request for Additional Documentation": [
                "We require additional supporting documentation to complete our review of your tax return. Please provide the requested evidence within 30 days.",
                "Following our examination of your submitted tax return, we need further clarification on certain items. Please provide the documentation listed in the enclosed schedule.",
                "To verify the claims made in your tax return, we require sight of original receipts and invoices. Please arrange to provide these documents for inspection.",
            ],
        }

        # Get templates for the specific subject, or default templates if subject not found
        if subject in content_templates:
            templates = content_templates[subject]
        else:
            templates = [
                "We are writing to inform you about your tax obligations for the current period. Please review the attached documents and ensure all requirements are met.",
                "Following our review of your tax affairs, we require your attention to the matters outlined in this correspondence.",
                "Please contact our office to discuss the tax matters relating to your business. We are available to assist with any queries you may have.",
            ]

        return random.choice(templates)
