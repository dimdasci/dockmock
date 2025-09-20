from dataclasses import dataclass
from datetime import date
from typing import List, Optional
from decimal import Decimal


@dataclass
class Address:
    street: str
    city: str
    postal_code: str
    country: str


@dataclass
class Company:
    name: str
    address: Address
    vat_number: str
    phone: Optional[str] = None
    email: Optional[str] = None
    website: Optional[str] = None


@dataclass
class InvoiceItem:
    description: str
    quantity: Decimal
    unit_price: Decimal
    vat_rate: Decimal = Decimal("0.21")  # Default 21% VAT

    @property
    def subtotal(self) -> Decimal:
        return self.quantity * self.unit_price

    @property
    def vat_amount(self) -> Decimal:
        return self.subtotal * self.vat_rate

    @property
    def total(self) -> Decimal:
        return self.subtotal + self.vat_amount


@dataclass
class Invoice:
    invoice_number: str
    invoice_date: date
    due_date: date
    supplier: Company
    customer: Company
    items: List[InvoiceItem]
    payment_terms: str = "30 days"
    currency: str = "EUR"

    @property
    def subtotal(self) -> Decimal:
        return sum((item.subtotal for item in self.items), Decimal("0"))

    @property
    def vat_total(self) -> Decimal:
        return sum((item.vat_amount for item in self.items), Decimal("0"))

    @property
    def total_amount(self) -> Decimal:
        return sum((item.total for item in self.items), Decimal("0"))


@dataclass
class Transaction:
    date: date
    description: str
    amount: Decimal
    balance: Decimal
    reference: Optional[str] = None


@dataclass
class BankStatement:
    account_holder: Company
    account_number: str
    iban: str
    bank_name: str
    bank_address: Address
    statement_date: date
    period_start: date
    period_end: date
    opening_balance: Decimal
    closing_balance: Decimal
    transactions: List[Transaction]
    currency: str = "EUR"


@dataclass
class TaxLetter:
    reference_number: str
    letter_date: date
    tax_authority: Company
    taxpayer: Company
    subject: str
    content: str
    due_date: Optional[date] = None
    amount_due: Optional[Decimal] = None
    currency: str = "EUR"
