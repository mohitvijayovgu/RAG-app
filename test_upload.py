import requests
import sys
import os

# Check if file path is provided
if len(sys.argv) > 1:
    file_path = sys.argv[1]
else:
    # Look for any PDF file in current directory
    pdf_files = [f for f in os.listdir('.') if f.endswith('.pdf')]
    if pdf_files:
        file_path = pdf_files[0]
        print(f"Using file: {file_path}")
    else:
        print("No PDF file found. Please provide a file path as argument.")
        print("Usage: python test_upload.py <path_to_pdf>")
        sys.exit(1)

if not os.path.exists(file_path):
    print(f"Error: File '{file_path}' not found!")
    sys.exit(1)

# Upload the file
url = "http://127.0.0.1:8000/upload-doc"
with open(file_path, 'rb') as f:
    files = {'file': (os.path.basename(file_path), f, 'application/pdf')}
    response = requests.post(url, files=files)

print(f"\nStatus Code: {response.status_code}")
print(f"Response: {response.json()}")
