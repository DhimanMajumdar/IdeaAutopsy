from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.graph.autopsy_graph import create_graph
from backend.pdf_generator import generate_autopsy_pdf, clean_pdf_text
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="IdeaAutopsy API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class IdeaRequest(BaseModel):
    idea: str
    api_key: str = None

class AutopsyResponse(BaseModel):
    logic_attack: str
    numbers_attack: str
    blindspot_attack: str
    reality_attack: str
    judge_verdict: str
    survivability_score: int

class PDFRequest(BaseModel):
    idea: str
    logic_attack: str
    numbers_attack: str
    blindspot_attack: str
    reality_attack: str
    judge_verdict: str
    survivability_score: int

# Initialize graph once
graph = create_graph()

@app.post("/autopsy", response_model=AutopsyResponse)
async def run_autopsy(request: IdeaRequest):
    if not request.idea.strip():
        raise HTTPException(status_code=400, detail="Idea cannot be empty")
    if not request.api_key or not request.api_key.strip():
        raise HTTPException(status_code=400, detail="Groq API Key is required")
    
    try:
        # Run the graph
        initial_state = {"idea": request.idea, "api_key": request.api_key}
        result = graph.invoke(initial_state)
        
        return AutopsyResponse(
            logic_attack=clean_pdf_text(result.get("logic_attack", "")),
            numbers_attack=clean_pdf_text(result.get("numbers_attack", "")),
            blindspot_attack=clean_pdf_text(result.get("blindspot_attack", "")),
            reality_attack=clean_pdf_text(result.get("reality_attack", "")),
            judge_verdict=clean_pdf_text(result.get("judge_verdict", "")),
            survivability_score=result.get("survivability_score", 0)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/autopsy/pdf")
async def get_autopsy_pdf(request: PDFRequest):
    try:
        pdf_bytes = generate_autopsy_pdf(request.model_dump())
        
        # Return PDF bytes as a response
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={
                "Content-Disposition": "attachment; filename=idea_autopsy_report.pdf"
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF generation failed: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

