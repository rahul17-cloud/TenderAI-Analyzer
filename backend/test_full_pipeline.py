import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.ingestion.pdf_parser import extract_text_from_pdf
from src.nlp.criteria_extractor import extract_criteria
from src.matching.matcher import match
from src.decision.engine import final_decision

print("=" * 60)
print("TenderAI Full Pipeline Test")
print("=" * 60)

# Find test files
test_files = []
temp_dir = "temp"
if os.path.exists(temp_dir):
    for f in os.listdir(temp_dir):
        if f.endswith(".pdf"):
            test_files.append(os.path.join(temp_dir, f))

if not test_files:
    print("\nNo test PDFs found in temp directory.")
    print("Creating sample text-based test...")
    
    # Test with sample text
    sample_tender_text = """
    Tender Requirements:
    1. The bidder must have at least 5 years of experience.
    2. ISO 9001 certification is required.
    3. Minimum annual turnover of $1 million.
    4. Must provide GST registration details.
    5. Team should include certified project managers.
    """
    
    sample_bidder_text = """
    Our company has 8 years of experience. We hold ISO 9001 certification.
    Our annual turnover is $2.5 million. We are GST registered.
    Our team has 5 certified project managers.
    """
    
    print("\n--- Step 1: Extract Criteria ---")
    criteria = extract_criteria(sample_tender_text)
    print(f"Extracted {len(criteria)} criteria:")
    for i, c in enumerate(criteria, 1):
        print(f"  {i}. {c[:60]}...")
    
    print("\n--- Step 2: Semantic Matching ---")
    results = match(criteria, sample_bidder_text)
    print(f"Matching complete for {len(results)} criteria")
    
    print("\n--- Step 3: Final Decision ---")
    decision = final_decision(results)
    print(f"Decision: {decision}")
    
    print("\n--- Individual Results ---")
    for i, r in enumerate(results, 1):
        print(f"\n  {i}. {r['criterion'][:50]}...")
        print(f"     Status: {r['status']} | Confidence: {r['confidence']}")
    
else:
    print(f"\nFound {len(test_files)} test PDF(s):")
    for f in test_files:
        print(f"  - {os.path.basename(f)}")
    
    if len(test_files) >= 2:
        tender_path = test_files[0]
        bidder_path = test_files[1]
        
        print(f"\nTesting with:")
        print(f"  Tender: {os.path.basename(tender_path)}")
        print(f"  Bidder: {os.path.basename(bidder_path)}")
        
        print("\n--- Step 1: Extract Tender Text ---")
        tender_text = extract_text_from_pdf(tender_path)
        print(f"Extracted {len(tender_text)} characters")
        
        print("\n--- Step 2: Extract Bidder Text ---")
        bidder_text = extract_text_from_pdf(bidder_path)
        print(f"Extracted {len(bidder_text)} characters")
        
        print("\n--- Step 3: Extract Criteria ---")
        criteria = extract_criteria(tender_text)
        print(f"Extracted {len(criteria)} criteria")
        
        print("\n--- Step 4: Semantic Matching ---")
        results = match(criteria, bidder_text)
        print(f"Matching complete")
        
        print("\n--- Step 5: Final Decision ---")
        decision = final_decision(results)
        print(f"Decision: {decision}")

print("\n" + "=" * 60)
print("Test complete!")
print("=" * 60)
