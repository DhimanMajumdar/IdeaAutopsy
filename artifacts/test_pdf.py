import sys
import os

# Add parent directory to path to import backend
sys.path.append(r"c:\Users\dhima\OneDrive\Desktop\IdeaAutopsy")

from backend.pdf_generator import generate_autopsy_pdf

# Mock data containing unicode quotes and rupee symbol
test_data = {
    "idea": "I want to open a Chai stall and earn ₹30LPA.",
    "logic_attack": "This is logic attack with smart quotes: “bad logic”.",
    "numbers_attack": "Numbers attack with bullets: • Point 1 • Point 2.",
    "blindspot_attack": "Blindspot attack.",
    "reality_attack": "Reality check agent details.",
    "judge_verdict": "This is judge verdict: SURVIVABILITY SCORE: 20/100",
    "survivability_score": 20
}

try:
    print("Trying to generate PDF...")
    pdf_bytes = generate_autopsy_pdf(test_data)
    print(f"PDF successfully generated! Size: {len(pdf_bytes)} bytes")
except Exception as e:
    import traceback
    print("FAILED to generate PDF:")
    traceback.print_exc()
