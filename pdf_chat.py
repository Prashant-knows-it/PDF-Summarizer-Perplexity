import os
import requests
from PyPDF2 import PdfReader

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
    print(f"Extracting text from PDF: {pdf_path}")
    reader = PdfReader(pdf_path)
    text = ""
    
    for page_num, page in enumerate(reader.pages, 1):
        page_text = page.extract_text()
        text += f"\n--- Page {page_num} ---\n{page_text}"
    
    print(f"✓ Extracted text from {len(reader.pages)} pages")
    return text

def chat_with_perplexity(messages):
    """
    Send messages to Perplexity API and get a response.
    
    Args:
        messages: List of message dictionaries with 'role' and 'content'
        
    Returns:
        Response text from Perplexity API
    """
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "sonar-pro",
        "messages": messages,
        "temperature": 0.2,
        "max_tokens": 2000
    }
    
    response = requests.post(API_URL, headers=headers, json=payload)
    
    if response.status_code == 200:
        result = response.json()
        return result['choices'][0]['message']['content']
    else:
        return f"Error: {response.status_code} - {response.text}"

def main():
    """
    Main function to run the PDF chat application.
    """
    print("=" * 70)
    print("PDF Chat - Interactive Q&A with your PDF using Perplexity AI")
    print("=" * 70)
    print()
    
    # Get PDF file path from user
    pdf_path = input("Enter the path to your PDF file: ").strip().strip('"').strip("'")
    
    # Validate file
    if not os.path.exists(pdf_path):
        print(f"Error: File not found at {pdf_path}")
        return
    
    if not pdf_path.lower().endswith('.pdf'):
        print("Error: File must be a PDF (.pdf extension)")
        return
    
    file_size_mb = os.path.getsize(pdf_path) / (1024 * 1024)
    if file_size_mb > 50:
        print(f"Error: File size ({file_size_mb:.2f} MB) exceeds the 50 MB limit")
        return
    
    print(f"File size: {file_size_mb:.2f} MB")
    print()
    
    # Extract PDF text
    pdf_text = extract_text_from_pdf(pdf_path)
    
    # Initialize conversation with PDF context
    conversation_history = [
        {
            "role": "system",
            "content": f"You are a helpful assistant that answers questions about the following PDF document. Use the document content to provide accurate and detailed answers.\n\nPDF Content:\n{pdf_text}"
        }
    ]
    
    print()
    print("=" * 70)
    print("Chat started! Ask questions about your PDF.")
    print("Commands: 'quit' or 'exit' to end, 'clear' to start new conversation")
    print("=" * 70)
    print()
    
    # Chat loop
    while True:
        # Get user question
        user_input = input("You: ").strip()
        
        if not user_input:
            continue
        
        # Check for commands
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\nGoodbye! 👋")
            break
        
        if user_input.lower() == 'clear':
            conversation_history = [conversation_history[0]]  # Keep only system message
            print("\n✓ Conversation cleared. Starting fresh!\n")
            continue
        
        # Add user message to conversation
        conversation_history.append({
            "role": "user",
            "content": user_input
        })
        
        # Get AI response
        print("\nAI: ", end="", flush=True)
        response = chat_with_perplexity(conversation_history)
        print(response)
        print()
        
        # Add AI response to conversation history
        conversation_history.append({
            "role": "assistant",
            "content": response
        })
        
        # Optional: Save conversation
        if len(conversation_history) > 3:  # System + at least one Q&A pair
            save_option = input("Save this conversation? (y/n): ").strip().lower()
            if save_option == 'y':
                output_path = pdf_path.rsplit('.', 1)[0] + '_conversation.txt'
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(f"PDF Chat Conversation\n")
                    f.write(f"PDF: {pdf_path}\n")
                    f.write("=" * 70 + "\n\n")
                    
                    # Skip system message, write only user-AI exchanges
                    for i in range(1, len(conversation_history), 2):
                        if i < len(conversation_history):
                            f.write(f"Q: {conversation_history[i]['content']}\n\n")
                        if i + 1 < len(conversation_history):
                            f.write(f"A: {conversation_history[i + 1]['content']}\n\n")
                            f.write("-" * 70 + "\n\n")
                
                print(f"✓ Conversation saved to: {output_path}\n")

if __name__ == "__main__":
    main()
