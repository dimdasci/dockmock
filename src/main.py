from pathlib import Path
import click
from dotenv import load_dotenv

from .generators.invoice_generator import InvoiceGenerator
from .generators.statement_generator import StatementGenerator
from .generators.tax_letter_generator import TaxLetterGenerator
from .utils.fake_data import FakeDataGenerator

load_dotenv()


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
def cli(
    invoices: int,
    statements: int,
    tax_letters: int,
    output: str,
    with_artifacts: bool,
    language: str,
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
            filename = output_path / f"invoice_{i+1:03d}.pdf"
            invoice_gen.generate(filename)
            click.echo(f"  Generated: {filename}")

    if statements > 0:
        click.echo(f"Generating {statements} bank statements...")
        statement_gen = StatementGenerator(fake_data, with_artifacts)
        for i in range(statements):
            filename = output_path / f"statement_{i+1:03d}.pdf"
            statement_gen.generate(filename)
            click.echo(f"  Generated: {filename}")

    if tax_letters > 0:
        click.echo(f"Generating {tax_letters} tax letters...")
        tax_gen = TaxLetterGenerator(fake_data, with_artifacts)
        for i in range(tax_letters):
            filename = output_path / f"tax_letter_{i+1:03d}.pdf"
            tax_gen.generate(filename)
            click.echo(f"  Generated: {filename}")

    click.echo(f"✓ Generated {total_docs} documents successfully!")


if __name__ == "__main__":
    cli()
