# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview
DocKMock is a Python utility for generating realistic mock documents (invoices, bank statements, tax correspondence) with scanning artifacts for testing document automation systems. The project uses uv package manager and targets European SMB document workflows.

## Development Commands

### Package Management
```bash
# Install dependencies
uv sync

# Add new dependency
uv add <package-name>

# Remove dependency
uv remove <package-name>
```

### Code Quality
```bash
# Check code formatting
make format-check

# Format code
make format

# Check linting
make lint

# Fix linting issues automatically
make lint-fix

# Check types with mypy
make typecheck

# Run all quality checks (lint + format + types)
make quality

# Fix all quality issues
make quality-fix

# Alternative: Run commands directly
uv run black --check .    # Check formatting
uv run black .            # Format code
uv run ruff check .       # Check linting
uv run ruff check --fix . # Fix linting
uv run mypy src/          # Check types
```

#### Tool Responsibilities
- **Ruff**: Code style, imports, unused variables, complexity (NOT type checking)
- **Black**: Code formatting
- **MyPy**: Static type analysis, return type validation, type compatibility

### Installing and Running the Application

#### Installation
```bash
# Install as a global command
uv tool install .

# Alternative: Install in development mode
uv pip install -e .
```

#### Usage
```bash
# Direct command (after uv tool install)
dockmock --invoices 10 --statements 5 --tax-letters 3 --output ./test_docs/
dockmock --invoices 5 --statements 5 --with-artifacts --random-names --output ./realistic_docs/

# Development mode
uv run python main.py --invoices 10 --statements 5 --tax-letters 3 --output ./test_docs/
```

## Architecture Overview

The project follows a modular architecture with clear separation of concerns:

### Core Components
- **CLI Interface**: Main entry point with argument parsing for document generation parameters
- **Document Generators**: Specialized generators for each document type (invoices, bank statements, tax letters)
- **PDF Rendering**: Professional document templates with multi-page layout support
- **Scanning Artifacts**: Post-processing to add realistic scanning effects (rotation, noise, blur)
- **Data Generation**: Fake but realistic European business data using Faker and Claude API

### Planned Project Structure
```
src/
├── main.py                 # CLI entry point
├── generators/             # Document type generators
│   ├── invoice_generator.py
│   ├── statement_generator.py
│   └── tax_letter_generator.py
├── models/
│   └── document_models.py  # Data structures
├── rendering/
│   ├── pdf_renderer.py     # PDF generation
│   └── artifacts.py        # Scanning effects
└── utils/
    ├── fake_data.py        # European data patterns
    └── claude_client.py    # AI content generation
```

### Key Dependencies (Planned)
- **PDF Generation**: reportlab, fpdf, or similar
- **Image Processing**: Pillow/PIL for scanning artifacts
- **Data Generation**: Faker for base data, Claude API for realistic content
- **Code Quality**: Black formatter, Ruff linter

### Document Types
1. **Supplier Invoices**: Company headers, line items, VAT calculations
2. **Bank Statements**: Transaction lists, running balances, bank branding
3. **Tax Authority Correspondence**: Official letterhead, formal language, legal notices

### Realism Features
- **Visual Complexity**: Logos, professional layouts, varying fonts
- **Scanning Artifacts**: 1-3° rotation, scanner grain, uneven lighting, motion blur
- **Fake Data**: Realistic company names, valid format VAT/IBAN numbers, believable transactions

## Environment Variables
- API keys for Claude API (for content generation)
- Configurable templates and styles