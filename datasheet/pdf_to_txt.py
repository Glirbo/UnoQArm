#!/usr/bin/env python3
"""
PDF to Text Converter
Converts PDF files to plain text files.
"""

import sys
import argparse
from pathlib import Path

try:
    from pypdf import PdfReader
except ImportError:
    print("Error: pypdf library not found.")
    print("Install it with: pip install pypdf")
    sys.exit(1)


def pdf_to_txt(pdf_path, output_path=None):
    """
    Convert a PDF file to a text file.

    Args:
        pdf_path: Path to the input PDF file
        output_path: Path to the output text file (optional)

    Returns:
        Path to the created text file
    """
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    if not pdf_path.suffix.lower() == '.pdf':
        raise ValueError(f"Input file must be a PDF: {pdf_path}")

    # Determine output path
    if output_path is None:
        output_path = pdf_path.with_suffix('.txt')
    else:
        output_path = Path(output_path)

    # Read PDF and extract text
    try:
        reader = PdfReader(str(pdf_path))
        text_content = []

        print(f"Processing {len(reader.pages)} pages...")

        for i, page in enumerate(reader.pages, 1):
            text = page.extract_text()
            if text:
                text_content.append(f"--- Page {i} ---\n")
                text_content.append(text)
                text_content.append("\n\n")

        # Write to text file
        full_text = "".join(text_content)
        output_path.write_text(full_text, encoding='utf-8')

        print(f"Successfully converted: {pdf_path}")
        print(f"Output saved to: {output_path}")
        return output_path

    except Exception as e:
        raise RuntimeError(f"Error processing PDF: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Convert PDF files to plain text",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s document.pdf
  %(prog)s document.pdf -o output.txt
  %(prog)s input.pdf --output result.txt
        """
    )

    parser.add_argument(
        'pdf_file',
        help='Path to the PDF file to convert'
    )

    parser.add_argument(
        '-o', '--output',
        help='Output text file path (default: same name as PDF with .txt extension)',
        default=None
    )

    args = parser.parse_args()

    try:
        pdf_to_txt(args.pdf_file, args.output)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
