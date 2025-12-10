# PDF Summarizer with Perplexity API

A simple Python application that uploads PDF files to Perplexity API and generates comprehensive summaries.

## Features

- Upload any PDF file (up to 50 MB)
- Get AI-generated summaries using Perplexity's Sonar Pro model
- Save summaries to text files
- Simple command-line interface

## Installation

1. Make sure you have Python 3.7+ installed

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the application:
```bash
python pdf_summarizer.py
```

2. Enter the path to your PDF file when prompted

3. Wait for the summary to be generated

4. Optionally save the summary to a text file

## Example

```
Enter the path to your PDF file: C:\Documents\report.pdf
File size: 2.45 MB

Encoding PDF: C:\Documents\report.pdf
Sending request to Perplexity API...

============================================================
SUMMARY
============================================================

[Your PDF summary will appear here]

============================================================

Would you like to save this summary to a file? (y/n): y
Summary saved to: C:\Documents\report_summary.txt
```

## Requirements

- Python 3.7+
- requests library
- Valid Perplexity API key (already configured)

## Limitations

- Maximum file size: 50 MB
- Only PDF files are supported
- Requires internet connection

## API Information

This application uses the Perplexity Sonar Pro model for generating summaries. The API key is already configured in the application.
