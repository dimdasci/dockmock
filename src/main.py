import uuid
import random
import re
from pathlib import Path
from typing import Optional
import click
from dotenv import load_dotenv

from .generators.invoice_generator import InvoiceGenerator
from .generators.statement_generator import StatementGenerator
from .generators.tax_letter_generator import TaxLetterGenerator
from .utils.fake_data import FakeDataGenerator

load_dotenv()


def generate_realistic_filename(doc_type: str, fake_data: FakeDataGenerator) -> str:
    """Generate realistic filename that simulates real incoming business documents."""

    # Generate company name components for use in filenames
    company_name = fake_data.fake.company()
    # Clean company name - remove special chars and take first word or two
    clean_company = re.sub(r"[^\w\s]", "", company_name)
    company_parts = clean_company.split()
    short_company = company_parts[0][:8] if company_parts else "Company"

    # Generate various realistic filename patterns
    patterns = []

    if doc_type == "invoice":
        patterns = [
            # Direct invoice naming
            f"Invoice_{random.randint(100000, 999999)}",
            f"INV_{random.randint(1000, 9999)}_{random.randint(10, 99)}",
            f"INV{random.randint(100000, 999999)}",
            # Company-based naming
            f"{short_company}_Invoice_{random.randint(100, 999)}",
            f"{short_company}_{random.randint(2020, 2024)}_{random.randint(1000, 9999)}",
            f"Bill_{short_company}_{random.randint(100, 999)}",
            # Mixed/ambiguous naming
            f"Document_{random.randint(100000, 999999)}",
            f"Scan_{random.randint(10000, 99999)}",
            f"{short_company}_doc_{str(uuid.uuid4())[:6]}",
            f"received_{random.randint(1000, 9999)}",
            f"attachment_{random.randint(100, 999)}",
            # Date-based
            f"{random.randint(2020, 2024)}{random.randint(1, 12):02d}{random.randint(1, 28):02d}_{random.randint(1, 99)}",
            f"inv{random.randint(100000, 999999)}",
        ]
    elif doc_type == "statement":
        patterns = [
            # Bank statement patterns
            f"Statement_{random.randint(100000, 999999)}",
            f"STMT_{random.randint(2020, 2024)}_{random.randint(1, 12):02d}",
            f"BankStatement_{random.randint(1000, 9999)}",
            # Account-based
            f"Account_{random.randint(10000000, 99999999)}_{random.randint(1, 12):02d}",
            f"{short_company}_Statement_{random.randint(100, 999)}",
            f"Monthly_{short_company}_{random.randint(1, 12):02d}{random.randint(2020, 2024)}",
            # Generic/ambiguous
            f"Document_{random.randint(100000, 999999)}",
            f"Financial_Report_{random.randint(100, 999)}",
            f"banking_{str(uuid.uuid4())[:8]}",
            f"export_{random.randint(10000, 99999)}",
            f"report_{random.randint(1000, 9999)}",
            # Date patterns
            f"{random.randint(2020, 2024)}{random.randint(1, 12):02d}_statement",
            f"stmt{random.randint(100000, 999999)}",
        ]
    else:  # tax_letter
        patterns = [
            # Tax authority patterns
            f"Tax_Notice_{random.randint(100000, 999999)}",
            f"HMRC_{random.randint(2020, 2024)}_{random.randint(1000, 9999)}",
            f"TaxLetter_{random.randint(1000, 9999)}",
            f"Notice_{random.randint(100000, 999999)}",
            # Company-based
            f"{short_company}_Tax_{random.randint(100, 999)}",
            f"VAT_{short_company}_{random.randint(1, 12):02d}{random.randint(2020, 2024)}",
            # Official/formal
            f"Official_Notice_{random.randint(1000, 9999)}",
            f"Correspondence_{random.randint(100000, 999999)}",
            f"Letter_{str(uuid.uuid4())[:8]}",
            # Generic government
            f"Government_Doc_{random.randint(1000, 9999)}",
            f"Authority_Letter_{random.randint(100, 999)}",
            f"correspondence_{random.randint(10000, 99999)}",
            f"notice{random.randint(100000, 999999)}",
        ]

    return f"{random.choice(patterns)}.pdf"


def generate_filename(
    doc_type: str,
    index: int,
    random_names: bool,
    fake_data: Optional[FakeDataGenerator] = None,
) -> str:
    """Generate filename based on whether random names are requested."""
    if random_names and fake_data:
        return generate_realistic_filename(doc_type, fake_data)
    else:
        return f"{doc_type}_{index+1:03d}.pdf"


@click.command()
@click.option("--invoices", default=0, help="Number of invoice documents to generate")
@click.option(
    "--statements", default=0, help="Number of bank statement documents to generate"
)
@click.option(
    "--tax-letters",
    default=0,
    help="Number of tax correspondence documents to generate",
)
@click.option(
    "--output",
    default="./generated_docs/",
    help="Output directory for generated documents",
)
@click.option(
    "--with-artifacts/--no-artifacts", default=False, help="Enable scanning artifacts"
)
@click.option("--language", default="en", help="Document language (en, de, fr)")
@click.option(
    "--random-names",
    is_flag=True,
    help="Generate random filenames instead of sequential numbering",
)
def cli(
    invoices: int,
    statements: int,
    tax_letters: int,
    output: str,
    with_artifacts: bool,
    language: str,
    random_names: bool,
) -> None:
    """Generate realistic mock documents for testing document automation systems."""

    if invoices == 0 and statements == 0 and tax_letters == 0:
        click.echo("Please specify at least one document type to generate.")
        click.echo("Use --help for more information.")
        return

    output_path = Path(output)
    output_path.mkdir(parents=True, exist_ok=True)

    fake_data = FakeDataGenerator(language=language)

    total_docs = invoices + statements + tax_letters
    click.echo(f"Generating {total_docs} documents in {output_path}")

    if invoices > 0:
        click.echo(f"Generating {invoices} invoices...")
        invoice_gen = InvoiceGenerator(fake_data, with_artifacts)
        for i in range(invoices):
            filename = output_path / generate_filename(
                "invoice", i, random_names, fake_data
            )
            invoice_gen.generate(filename)
            click.echo(f"  Generated: {filename}")

    if statements > 0:
        click.echo(f"Generating {statements} bank statements...")
        statement_gen = StatementGenerator(fake_data, with_artifacts)
        for i in range(statements):
            filename = output_path / generate_filename(
                "statement", i, random_names, fake_data
            )
            statement_gen.generate(filename)
            click.echo(f"  Generated: {filename}")

    if tax_letters > 0:
        click.echo(f"Generating {tax_letters} tax letters...")
        tax_gen = TaxLetterGenerator(fake_data, with_artifacts)
        for i in range(tax_letters):
            filename = output_path / generate_filename(
                "tax_letter", i, random_names, fake_data
            )
            tax_gen.generate(filename)
            click.echo(f"  Generated: {filename}")

    click.echo(f"✓ Generated {total_docs} documents successfully!")


if __name__ == "__main__":
    cli()
