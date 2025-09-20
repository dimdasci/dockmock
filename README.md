# DocKMock

A Python utility for generating realistic mock documents with scanning artifacts for testing document automation systems.

## Purpose

DocKMock creates professional-looking PDF documents that simulate real European SMB (Small-Medium Business) document workflows. It's designed to help developers and testers create realistic test datasets for:

- Document processing pipelines
- OCR (Optical Character Recognition) systems
- Document automation software
- Machine learning training datasets
- Business process testing

## Features

### Document Types
- **Supplier Invoices** - Professional invoices with line items, VAT calculations, and company details
- **Bank Statements** - Realistic bank statements with transaction histories and running balances
- **Tax Authority Correspondence** - Official tax letters with coherent subject-content matching

### Realism Features
- **European Business Data** - Realistic company names, addresses, VAT numbers, and IBANs
- **Professional Layouts** - Multi-page support, tables, headers, and structured formatting
- **Content Diversity** - 40+ invoice service types, 50+ transaction types, coherent tax letter templates
- **Smart Content Matching** - Tax letter subjects automatically paired with relevant content

### Scanning Artifacts
- **Document Rotation** - Random 1-3 degree tilts
- **Scanner Effects** - Noise, grain, and compression artifacts
- **Lighting Variations** - Uneven illumination simulation
- **Quality Degradation** - Motion blur and DPI variations

### Multi-language Support
- **English** (en) - UK-style formatting
- **German** (de) - German business standards
- **French** (fr) - French business conventions

## Installation

### Prerequisites
- Python 3.13+
- [uv](https://docs.astral.sh/uv/) package manager

### Install as Global Command
```bash
# Clone the repository
git clone <repository-url>
cd dockmock

# Install dependencies
uv sync --group dev

# Install globally
uv tool install .
```

### Alternative: Development Installation
```bash
uv pip install -e .
```

## Usage

### Basic Examples
```bash
# Generate mixed document set
dockmock --invoices 10 --statements 5 --tax-letters 3 --output ./test_docs/

# Generate only invoices
dockmock --invoices 20 --output ./invoices/

# Generate with scanning artifacts
dockmock --invoices 5 --statements 5 --with-artifacts --output ./realistic_docs/

# Generate German documents
dockmock --invoices 10 --language de --output ./german_docs/
```

### Command Line Options
- `--invoices INTEGER` - Number of invoice documents to generate
- `--statements INTEGER` - Number of bank statement documents to generate
- `--tax-letters INTEGER` - Number of tax correspondence documents to generate
- `--output PATH` - Output directory (default: `./generated_docs/`)
- `--with-artifacts` - Enable scanning artifacts (rotation, noise, blur)
- `--language TEXT` - Document language: `en`, `de`, `fr` (default: `en`)
- `--help` - Show help message

### Development Usage
```bash
# Run without installing
uv run python main.py --invoices 5 --output ./docs/

# Using Makefile shortcuts
make install    # Install globally
make test      # Generate test documents
make help      # Show all available commands
```

## Development

### Code Quality
```bash
# Check formatting and linting
make quality

# Fix all issues automatically
make quality-fix

# Individual commands
make format      # Format with Black
make lint        # Check with Ruff
make lint-fix    # Auto-fix linting issues
```

### Project Structure
```
dockmock/
├── src/
│   ├── generators/          # Document type generators
│   │   ├── invoice_generator.py
│   │   ├── statement_generator.py
│   │   └── tax_letter_generator.py
│   ├── models/
│   │   └── document_models.py  # Data structures
│   ├── rendering/
│   │   ├── pdf_renderer.py     # PDF generation
│   │   └── artifacts.py        # Scanning effects
│   ├── utils/
│   │   └── fake_data.py        # European data patterns
│   └── main.py                 # CLI entry point
├── Makefile                    # Development commands
├── pyproject.toml             # Project configuration
└── README.md
```

## Examples

### Quick Start
```bash
# Install and generate sample documents
uv tool install .
dockmock --invoices 3 --statements 2 --tax-letters 1 --output ./samples/
```

### Bulk Generation for Testing
```bash
# Generate large test dataset
dockmock --invoices 100 --statements 50 --tax-letters 25 --output ./test_dataset/

# Generate with artifacts for OCR testing
dockmock --invoices 50 --with-artifacts --output ./ocr_test/
```

### Multi-language Dataset
```bash
# English documents
dockmock --invoices 10 --language en --output ./docs_en/

# German documents
dockmock --invoices 10 --language de --output ./docs_de/

# French documents
dockmock --invoices 10 --language fr --output ./docs_fr/
```

## Technical Details

### Performance
- Generates 100+ documents in under 5 minutes
- Optimized PDF rendering with ReportLab
- Efficient fake data generation with Faker

### Dependencies
- **ReportLab** - Professional PDF generation
- **Pillow** - Image processing for scanning artifacts
- **Faker** - Realistic fake data generation
- **PyMuPDF** - PDF manipulation for artifacts
- **Click** - Command-line interface

### Output Quality
- Documents pass visual inspection as realistic business documents
- Scanning artifacts preserve 80%+ OCR success rate
- Professional layouts suitable for automation testing

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run quality checks: `make quality`
5. Submit a pull request

## License

[Add your license here]

## Support

For issues and questions, please use the GitHub issue tracker.