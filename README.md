# PDF Summarizer with Perplexity API

A Python application suite that uses Perplexity API to interact with PDF documents - both for generating summaries and having interactive conversations.

## Features

### PDF Summarizer (`pdf_summarizer.py`)
- Upload any PDF file (up to 50 MB)
- Get AI-generated summaries using Perplexity's Sonar Pro model
- Save summaries to text files
- Simple command-line interface

### PDF Chat (`pdf_chat.py`) - NEW! 🎉
- Interactive Q&A with your PDF documents
- Ask multiple questions about the same PDF
- Maintains conversation history for context-aware responses
- Save entire conversations to text files
- Commands: `quit`/`exit` to end, `clear` to start fresh

## Installation

1. Make sure you have Python 3.7+ installed

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### For Quick Summaries

1. Run the summarizer:
```bash
python pdf_summarizer.py
```

2. Enter the path to your PDF file when prompted

3. Wait for the summary to be generated

4. Optionally save the summary to a text file

### For Interactive Chat

1. Run the chat application:
```bash
python pdf_chat.py
```

2. Enter the path to your PDF file when prompted

3. Ask questions about your PDF! Examples:
   - "What are the main topics covered?"
   - "Explain the concept mentioned on page 5"
   - "Summarize the conclusion"
   - "What are the key takeaways?"

4. Type `quit` or `exit` to end the chat

5. Type `clear` to start a new conversation with the same PDF

## Examples

### PDF Summarizer Example
```
Enter the path to your PDF file: C:\Documents\report.pdf
File size: 2.45 MB

Extracting text from PDF: C:\Documents\report.pdf
Sending request to Perplexity API...

============================================================
SUMMARY
============================================================

[Your PDF summary will appear here]

============================================================

Would you like to save this summary to a file? (y/n): y
Summary saved to: C:\Documents\report_summary.txt
```

### PDF Chat Example
```
Enter the path to your PDF file: C:\Documents\report.pdf
File size: 2.45 MB
✓ Extracted text from 15 pages

======================================================================
Chat started! Ask questions about your PDF.
Commands: 'quit' or 'exit' to end, 'clear' to start new conversation
======================================================================

You: What is this document about?

AI: This document is a comprehensive report on...

You: Can you explain the methodology used?

AI: The methodology section describes...

You: quit

Goodbye! 👋
```

## Requirements

- Python 3.7+
- requests library
- PyPDF2 library
- Valid Perplexity API key (already configured)

## Limitations

- Maximum file size: 50 MB
- Only PDF files are supported
- Requires internet connection

## API Information

This application uses the Perplexity Sonar Pro model for generating summaries and answering questions. The API key is already configured in the application.
