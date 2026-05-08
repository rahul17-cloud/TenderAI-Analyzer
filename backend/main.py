import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

import tempfile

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

from src.storage.database import (
    create_analysis,
    get_analysis_files,
    init_db,
    update_analysis_result,
)

# ---------------------------------------------------
# Create FastAPI App
# ---------------------------------------------------

app = FastAPI()


def _write_temp_pdf(filename, content):
    _, extension = os.path.splitext(filename)
    suffix = extension if extension else ".pdf"
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
    try:
        temp_file.write(content)
        return temp_file.name
    finally:
        temp_file.close()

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


@app.on_event("startup")
def startup():
    init_db()

# ---------------------------------------------------
# Evaluation Route
# ---------------------------------------------------

@app.post("/evaluate")
async def evaluate(
    tender: UploadFile = File(...),
    bidder: UploadFile = File(...)
):

    print(f"--- Starting Evaluation for {tender.filename} and {bidder.filename} ---")
    tender_bytes = await tender.read()
    bidder_bytes = await bidder.read()

    analysis_id = create_analysis(
        tender.filename,
        tender_bytes,
        bidder.filename,
        bidder_bytes,
    )
    print(f"Stored analysis {analysis_id} in SQLite database.")

    stored_files = get_analysis_files(analysis_id)
    tender_path = _write_temp_pdf(
        stored_files["tender_filename"],
        stored_files["tender_pdf"],
    )
    bidder_path = _write_temp_pdf(
        stored_files["bidder_filename"],
        stored_files["bidder_pdf"],
    )

    # ---------------------------------------------------
    # Extract Tender Text
    # ---------------------------------------------------
    try:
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
        # Disabled for speed optimization - not used in frontend
        layoutlm_results = []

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

        update_analysis_result(
            analysis_id,
            decision,
            criteria,
            results,
            tender_text,
            bidder_text,
        )

        # ---------------------------------------------------
        # API Response
        # ---------------------------------------------------

        return {
            "analysis_id": analysis_id,
            "decision": decision,
            "criteria": criteria,
            "results": results,
            "layoutlm_results": layoutlm_results,
            "tender_text": tender_text,
            "bidder_text": bidder_text
        }
    except Exception as e:
        print(f"Error during evaluation: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=400, detail=f"Error processing documents: {str(e)}")
    finally:
        for path in (tender_path, bidder_path):
            if os.path.exists(path):
                os.remove(path)
