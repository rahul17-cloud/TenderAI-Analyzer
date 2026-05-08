import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.ingestion.pdf_parser import extract_text_from_pdf, OCR_AVAILABLE

print("=" * 60)
print("TenderAI PDF Parser Test")
print("=" * 60)
print(f"OCR Available: {OCR_AVAILABLE}")

# Find test files
test_files = []
temp_dir = "temp"
if os.path.exists(temp_dir):
    for f in os.listdir(temp_dir):
        if f.endswith(".pdf"):
            test_files.append(os.path.join(temp_dir, f))

if not test_files:
    print("\nNo test PDFs found in temp directory.")
else:
    print(f"\nFound {len(test_files)} test PDF(s):")
    for f in test_files:
        print(f"  - {os.path.basename(f)}")
    
    for pdf_path in test_files:
        print(f"\n--- Testing: {os.path.basename(pdf_path)} ---")
        try:
            text = extract_text_from_pdf(pdf_path, max_pages=3)
            print(f"Extracted {len(text)} characters")
            if len(text) > 0:
                print(f"First 200 chars:\n{text[:200]}...")
            else:
                print("WARNING: No text extracted!")
        except Exception as e:
            print(f"ERROR: {str(e)}")

print("\n" + "=" * 60)
print("Test complete!")
print("=" * 60)
