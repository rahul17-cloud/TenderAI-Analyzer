import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

import shutil

# ---------------------------------------------------
# PDF Parsing
# ---------------------------------------------------

from src.ingestion.pdf_parser import extract_text_from_pdf

# ---------------------------------------------------
# Tender Criteria Extraction
# ---------------------------------------------------

from src.nlp.criteria_extractor import extract_criteria

# ---------------------------------------------------
# Transformer Semantic Matching
# ---------------------------------------------------

from src.matching.matcher import match

# ---------------------------------------------------
# Final Decision Engine
# ---------------------------------------------------

from src.decision.engine import final_decision

# ---------------------------------------------------
# LayoutLM Integration
# ---------------------------------------------------

from src.utils.pdf_to_image import pdf_to_images

from src.nlp.layoutlm_extractor import (
    extract_layoutlm_entities
)

# ---------------------------------------------------
# Create FastAPI App
# ---------------------------------------------------

app = FastAPI()

# ---------------------------------------------------
# Enable CORS
# ---------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------
# Root Route
# ---------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "TenderAI Backend Running Successfully"
    }

# ---------------------------------------------------
# Evaluation Route
# ---------------------------------------------------

@app.post("/evaluate")
async def evaluate(
    tender: UploadFile = File(...),
    bidder: UploadFile = File(...)
):

    print(f"--- Starting Evaluation for {tender.filename} and {bidder.filename} ---")

    # ---------------------------------------------------
    # Create Temp Directory
    # ---------------------------------------------------

    os.makedirs("temp", exist_ok=True)

    # ---------------------------------------------------
    # File Paths
    # ---------------------------------------------------

    tender_path = f"temp/{tender.filename}"

    bidder_path = f"temp/{bidder.filename}"

    # ---------------------------------------------------
    # Save Tender File
    # ---------------------------------------------------

    with open(tender_path, "wb") as buffer:

        shutil.copyfileobj(tender.file, buffer)
    
    print("Saved tender file.")

    # ---------------------------------------------------
    # Save Bidder File
    # ---------------------------------------------------

    with open(bidder_path, "wb") as buffer:

        shutil.copyfileobj(bidder.file, buffer)
    
    print("Saved bidder file.")

    # ---------------------------------------------------
    # Extract Tender Text
    # ---------------------------------------------------

    tender_text = extract_text_from_pdf(
        tender_path
    )
    print(f"Extracted tender text. Length: {len(tender_text)}")

    # ---------------------------------------------------
    # Extract Bidder Text
    # ---------------------------------------------------

    bidder_text = extract_text_from_pdf(
        bidder_path
    )
    print(f"Extracted bidder text. Length: {len(bidder_text)}")

    # ---------------------------------------------------
    # Extract Tender Criteria
    # ---------------------------------------------------

    criteria = extract_criteria(
        tender_text
    )
    print(f"Extracted {len(criteria)} criteria.")

    # ---------------------------------------------------
    # Convert Bidder PDF → Images & LayoutLM Extraction
    # ---------------------------------------------------

    layoutlm_results = []
    
    try:
        print("Starting PDF to image conversion...")
        image_paths = pdf_to_images(
            bidder_path,
            max_pages=2 # Very strict limit for stability
        )
        print(f"Converted to {len(image_paths)} images.")

        for i, image_path in enumerate(image_paths):
            print(f"Extracting LayoutLM entities for image {i+1}...")
            extracted_entities = extract_layoutlm_entities(
                image_path
            )
            layoutlm_results.extend(
                extracted_entities
            )
        print("LayoutLM extraction complete.")
    except Exception as e:
        print(f"LayoutLM extraction skipped: {str(e)}")

    # ---------------------------------------------------
    # Semantic Matching
    # ---------------------------------------------------

    print("Starting semantic matching...")
    
    if not criteria:
        print("Warning: No criteria to match.")
        results = []
    else:
        results = match(
            criteria,
            bidder_text
        )
    print(f"Matching complete. Found {len(results)} matches.")

    # ---------------------------------------------------
    # Final Decision
    # ---------------------------------------------------

    print("Determining final decision...")
    decision = final_decision(
        results
    )
    print(f"Final Decision: {decision}")

    # ---------------------------------------------------
    # API Response
    # ---------------------------------------------------

    return {

        "decision": decision,

        "criteria": criteria,

        "results": results,

        "layoutlm_results": layoutlm_results,

        "tender_text": tender_text,

        "bidder_text": bidder_text
    }