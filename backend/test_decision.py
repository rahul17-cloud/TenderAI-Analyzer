import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.decision.engine import final_decision

print("=" * 60)
print("TenderAI Decision Logic Test")
print("=" * 60)

# Test case 1: 0% pass (should be NOT ELIGIBLE)
print("\nTest 1: 0% pass rate")
print("-" * 50)
results1 = [
    {"status": "FAIL", "confidence": 0.2},
    {"status": "FAIL", "confidence": 0.3},
    {"status": "FAIL", "confidence": 0.1},
    {"status": "FAIL", "confidence": 0.4},
    {"status": "FAIL", "confidence": 0.25}
]
decision1 = final_decision(results1)
print(f"Decision: {decision1}")
print(f"Expected: NOT ELIGIBLE")
print(f"Pass: {decision1 == 'NOT ELIGIBLE'}")

# Test case 2: 20% pass (should be NOT ELIGIBLE)
print("\nTest 2: 20% pass rate")
print("-" * 50)
results2 = [
    {"status": "PASS", "confidence": 0.6},
    {"status": "FAIL", "confidence": 0.3},
    {"status": "FAIL", "confidence": 0.2},
    {"status": "FAIL", "confidence": 0.4},
    {"status": "FAIL", "confidence": 0.1}
]
decision2 = final_decision(results2)
print(f"Decision: {decision2}")
print(f"Expected: NOT ELIGIBLE")
print(f"Pass: {decision2 == 'NOT ELIGIBLE'}")

# Test case 3: 29% pass (should be NOT ELIGIBLE)
print("\nTest 3: 29% pass rate")
print("-" * 50)
results3 = [{"status": "PASS", "confidence": 0.7}] * 29 + [{"status": "FAIL", "confidence": 0.3}] * 71
decision3 = final_decision(results3)
print(f"Decision: {decision3}")
print(f"Expected: NOT ELIGIBLE")
print(f"Pass: {decision3 == 'NOT ELIGIBLE'}")

# Test case 4: 30% pass (should be REVIEW)
print("\nTest 4: 30% pass rate")
print("-" * 50)
results4 = [{"status": "PASS", "confidence": 0.7}] * 3 + [{"status": "FAIL", "confidence": 0.3}] * 7
decision4 = final_decision(results4)
print(f"Decision: {decision4}")
print(f"Expected: REVIEW")
print(f"Pass: {decision4 == 'REVIEW'}")

# Test case 5: 50% pass (should be REVIEW)
print("\nTest 5: 50% pass rate")
print("-" * 50)
results5 = [
    {"status": "PASS", "confidence": 0.8},
    {"status": "PASS", "confidence": 0.75},
    {"status": "FAIL", "confidence": 0.4},
    {"status": "FAIL", "confidence": 0.3}
]
decision5 = final_decision(results5)
print(f"Decision: {decision5}")
print(f"Expected: REVIEW")
print(f"Pass: {decision5 == 'REVIEW'}")

# Test case 6: 70% pass (should be ELIGIBLE)
print("\nTest 6: 70% pass rate")
print("-" * 50)
results6 = [{"status": "PASS", "confidence": 0.8}] * 7 + [{"status": "FAIL", "confidence": 0.2}] * 3
decision6 = final_decision(results6)
print(f"Decision: {decision6}")
print(f"Expected: ELIGIBLE")
print(f"Pass: {decision6 == 'ELIGIBLE'}")

# Test case 7: 100% pass (should be ELIGIBLE)
print("\nTest 7: 100% pass rate")
print("-" * 50)
results7 = [
    {"status": "PASS", "confidence": 0.9},
    {"status": "PASS", "confidence": 0.85},
    {"status": "PASS", "confidence": 0.8},
    {"status": "PASS", "confidence": 0.95}
]
decision7 = final_decision(results7)
print(f"Decision: {decision7}")
print(f"Expected: ELIGIBLE")
print(f"Pass: {decision7 == 'ELIGIBLE'}")

# Test case 8: No criteria
print("\nTest 8: No criteria")
print("-" * 50)
results8 = []
decision8 = final_decision(results8)
print(f"Decision: {decision8}")
print(f"Expected: REVIEW")
print(f"Pass: {decision8 == 'REVIEW'}")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print("Decision Logic:")
print("  - < 30%:  NOT ELIGIBLE (REJECTED)")
print("  - 30-69%: REVIEW")
print("  - >= 70%: ELIGIBLE")
print("=" * 60)
