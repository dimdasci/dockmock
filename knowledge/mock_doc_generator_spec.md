# Mock Document Generator - Technical Specification

## Overview
Create a Python utility to generate realistic mock documents for testing document automation systems. The tool should produce PDF documents that simulate real European SMB document workflows, including scanning artifacts and visual complexity.

## Technical Stack
- **Python** with **uv** package manager
- **Black** formatter and **Ruff** linter
- **Claude API** for content generation
- **PDF generation libraries** (reportlab, fpdf, or similar)
- **Image processing** for scanning artifacts (Pillow/PIL)

## Document Types

### 1. Supplier Invoices
- Company headers with logos
- Invoice numbers, dates, due dates
- Line items with descriptions, quantities, unit prices
- VAT calculations and totals
- Supplier and customer details
- Payment terms and bank details

### 2. Bank Statements
- Bank letterhead and branding
- Account holder information
- Transaction lists with dates, descriptions, amounts
- Running balances
- Statement periods
- Bank contact information

### 3. Tax Authority Correspondence
- Official government letterhead
- Reference numbers and case IDs
- Formal language and legal notices
- Due dates and payment instructions
- Contact information and office details

## Document Realism Features

### Visual Complexity
- Company logos and branding elements
- Headers and footers with contact information
- Professional document layouts
- Varying fonts and text sizes
- Tables and structured data presentation

### Scanning Artifacts
- **Rotation**: Random 1-3 degree tilts
- **Noise**: Scanner grain and compression artifacts
- **Lighting**: Uneven illumination effects
- **Blur**: Slight motion blur simulation
- **Quality variations**: Different DPI and compression levels

### Fake Data Generation
- Realistic company names and addresses
- Valid format VAT numbers (fake values)
- Proper IBAN/bank account formats
- Believable transaction descriptions
- Appropriate monetary amounts and dates

## CLI Interface

### Command Structure
```bash
python generate_docs.py [OPTIONS]
```

### Parameters
- `--invoices INTEGER`: Number of invoice documents to generate
- `--statements INTEGER`: Number of bank statement documents to generate
- `--tax-letters INTEGER`: Number of tax correspondence documents to generate
- `--output PATH`: Output directory for generated documents (default: ./generated_docs/)
- `--with-artifacts`: Enable scanning artifacts (rotation, noise, etc.)
- `--language`: Document language (default: en, future: de, fr)
- `--help`: Show help message

### Example Usage
```bash
# Generate mixed document set
python generate_docs.py --invoices 10 --statements 5 --tax-letters 3 --output ./test_docs/

# Generate only invoices without artifacts
python generate_docs.py --invoices 20 --output ./clean_docs/

# Generate documents with scanning artifacts
python generate_docs.py --invoices 5 --statements 5 --with-artifacts --output ./realistic_docs/
```

## Project Structure
```
mock-doc-generator/
├── pyproject.toml              # uv configuration
├── src/
│   ├── __init__.py
│   ├── main.py                 # CLI entry point
│   ├── generators/
│   │   ├── __init__.py
│   │   ├── invoice_generator.py
│   │   ├── statement_generator.py
│   │   └── tax_letter_generator.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── document_models.py   # Data structures
│   ├── rendering/
│   │   ├── __init__.py
│   │   ├── pdf_renderer.py
│   │   └── artifacts.py        # Scanning effects
│   └── utils/
│       ├── __init__.py
│       ├── fake_data.py        # Data generation
│       └── claude_client.py    # AI content generation
├── tests/
│   ├── __init__.py
│   └── test_generators.py
├── README.md
└── .gitignore
```

## Implementation Requirements

### Data Generation
- Use Faker library for base data generation
- Create European-specific data patterns
- Ensure consistent company/customer relationships across documents
- Generate realistic transaction descriptions using Claude API

### PDF Rendering
- Create professional document templates
- Support multiple page layouts
- Handle tables and structured data
- Embed fonts and ensure cross-platform compatibility

### Scanning Artifacts Implementation
- Apply transformations to rendered PDFs
- Configurable artifact intensity
- Preserve document readability
- Support batch processing

### Quality Assurance
- Type hints throughout codebase
- Comprehensive error handling
- Logging for debugging
- Unit tests for core functionality

### Configuration Management
- Environment variables for API keys
- Configurable templates and styles
- Extensible document type system

## Success Criteria
- Generate 100+ documents in under 5 minutes
- Documents pass visual inspection as "realistic"
- Scanning artifacts don't break OCR completely (80%+ success rate)
- CLI interface is intuitive and well-documented
- Code passes linting and formatting checks
- Ready for integration with document processing pipeline

## Future Extensibility
- Support for additional document types
- Multiple language support
- Custom template system
- Integration with real company data sources
- Batch processing optimization