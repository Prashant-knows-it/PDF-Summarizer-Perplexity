import base64
import os
import requests
import json
from pathlib import Path

try:
    from PyPDF2 import PdfReader
except ImportError:
    PdfReader = None

# Perplexity API configuration
API_KEY = "pplx-U8SZ14GG**************************************"
API_URL = "https://api.perplexity.ai/chat/completions"

def extract_text_from_pdf(pdf_path):
    """
    Extract text content from a PDF file.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        Extracted text from the PDF
    """
    if PdfReader is None:
        raise ImportError("PyPDF2 is required. Install it with: pip install PyPDF2")
    
    print(f"Extracting text from PDF: {pdf_path}")
    reader = PdfReader(pdf_path)
    text = ""
    
    for page_num, page in enumerate(reader.pages, 1):
        page_text = page.extract_text()
        text += f"\n--- Page {page_num} ---\n{page_text}"
    
    return text

def summarize_pdf(pdf_path):
    """
    Extract text from PDF and send to Perplexity API for summarization.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        Summary text from Perplexity API
    """
    # Extract text from PDF
    pdf_text = extract_text_from_pdf(pdf_path)
    
    # Prepare the API request
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Create the message with PDF text
    prompt = f"""Please provide a comprehensive summary of this PDF document. Include the main topics, key points, and important details.

PDF Content:
{pdf_text}"""
    
    payload = {
        "model": "sonar-pro",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2,
        "max_tokens": 2000
    }
    
    # Make the API request
    print("Sending request to Perplexity API...")
    response = requests.post(API_URL, headers=headers, json=payload)
    
    # Check if request was successful
    if response.status_code == 200:
        result = response.json()
        summary = result['choices'][0]['message']['content']
        return summary
    else:
        error_msg = f"Error: {response.status_code} - {response.text}"
        print(error_msg)
        return error_msg

def main():
    """
    Main function to run the PDF summarizer.
    """
    print("=" * 60)
    print("PDF Summarizer using Perplexity API")
    print("=" * 60)
    print()
    
    # Get PDF file path from user
    pdf_path = input("Enter the path to your PDF file: ").strip()
    
    # Remove quotes if user wrapped the path in quotes
    pdf_path = pdf_path.strip('"').strip("'")
    
    # Check if file exists
    if not os.path.exists(pdf_path):
        print(f"Error: File not found at {pdf_path}")
        return
    
    # Check if file is a PDF
    if not pdf_path.lower().endswith('.pdf'):
        print("Error: File must be a PDF (.pdf extension)")
        return
    
    # Check file size (API limit is 50MB)
    file_size_mb = os.path.getsize(pdf_path) / (1024 * 1024)
    if file_size_mb > 50:
        print(f"Error: File size ({file_size_mb:.2f} MB) exceeds the 50 MB limit")
        return
    
    print(f"File size: {file_size_mb:.2f} MB")
    print()
    
    # Get summary
    summary = summarize_pdf(pdf_path)
    
    # Display summary
    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print()
    print(summary)
    print()
    print("=" * 60)
    
    # Ask if user wants to save the summary
    save_option = input("\nWould you like to save this summary to a file? (y/n): ").strip().lower()
    if save_option == 'y':
        output_path = pdf_path.rsplit('.', 1)[0] + '_summary.txt'
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(summary)
        print(f"Summary saved to: {output_path}")

if __name__ == "__main__":
    main()
