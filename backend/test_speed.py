import time
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.nlp.semantic_matcher import batch_match_criteria, criterion_match, _load_model

# Sample test data
sample_criteria = [
    "The bidder must have at least 5 years of experience in similar projects.",
    "The company shall provide ISO 9001 certification.",
    "Minimum annual turnover of $1 million is required.",
    "Bidders must submit GST registration details.",
    "The team should include certified project managers.",
    "Previous experience with government contracts is mandatory.",
    "Financial statements for the last 3 years must be provided.",
    "The bidder shall have a valid trade license.",
    "Insurance coverage for the project period is required.",
    "Technical specifications must meet all requirements."
]

sample_bidder_text = """
Our company has been in business for over 8 years, successfully completing similar projects for various clients. We hold ISO 9001 certification since 2018 and maintain rigorous quality standards. Our annual turnover exceeds $2.5 million, and we have a strong financial track record. We are fully GST registered and all our tax documents are in order.

Our team consists of 5 certified project managers with extensive experience in managing complex projects. We have successfully delivered multiple government contracts in the past 5 years. Our financial statements for the last 3 years are audited and available for review. We hold a valid trade license and all necessary permits. Comprehensive insurance coverage is in place for all our projects. We ensure all technical specifications are met with our cutting-edge solutions.
"""

print("=" * 60)
print("TenderAI Speed Optimization Test")
print("=" * 60)

# Pre-load model first to eliminate model loading time from comparison
print("\nPre-loading SBERT model...")
_load_model()
print("Model loaded.")

# Test batch processing (optimized)
print("\n1. Testing Batch Processing (Optimized):")
print("-" * 50)
start_batch = time.time()
results_batch = batch_match_criteria(sample_criteria, sample_bidder_text)
end_batch = time.time()
batch_time = end_batch - start_batch
print(f"Time taken: {batch_time:.4f} seconds")
print(f"Processed {len(sample_criteria)} criteria")

# Test sequential processing (original approach)
print("\n2. Testing Sequential Processing (Original Approach):")
print("-" * 50)
start_seq = time.time()
results_seq = []
for criterion in sample_criteria:
    result = criterion_match(criterion, sample_bidder_text)
    results_seq.append(result)
end_seq = time.time()
seq_time = end_seq - start_seq
print(f"Time taken: {seq_time:.4f} seconds")
print(f"Processed {len(sample_criteria)} criteria")

# Calculate speed improvement
print("\n" + "=" * 60)
print("SPEED IMPROVEMENT SUMMARY")
print("=" * 60)
speedup = seq_time / batch_time if batch_time > 0 else 0
print(f"Sequential time:  {seq_time:.4f}s")
print(f"Batch time:       {batch_time:.4f}s")
if speedup > 1:
    print(f"Speed improvement: {speedup:.2f}x faster!")
else:
    print(f"Speed: {1/speedup:.2f}x slower (likely due to small test size)")
print("=" * 60)

# Verify results are consistent
print("\nVerifying results consistency...")
consistent = True
for i in range(len(sample_criteria)):
    if results_batch[i]["status"] != results_seq[i]["status"]:
        consistent = False
        print(f"  Mismatch at criterion {i+1}:")
        print(f"    Batch: {results_batch[i]['status']} (conf: {results_batch[i]['confidence']})")
        print(f"    Seq:   {results_seq[i]['status']} (conf: {results_seq[i]['confidence']})")

if consistent:
    print("[OK] All results are consistent between batch and sequential processing!")

print("\nSample results (first 3 criteria):")
for i, result in enumerate(results_batch[:3]):
    print(f"\n  Criterion {i+1}: {result['criterion'][:60]}...")
    print(f"  Status: {result['status']} | Confidence: {result['confidence']}")
    print(f"  Evidence: {result['evidence'][:80]}...")

print("\n" + "=" * 60)
print("Note: For larger documents with more criteria,")
print("batch processing will show much greater improvement!")
print("=" * 60)
