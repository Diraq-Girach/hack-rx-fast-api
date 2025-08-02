from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import List

app = FastAPI()

# --- 1. Define input JSON structure ---
class QueryRequest(BaseModel):
    documents: str
    questions: List[str]

# --- 2. Define response JSON structure ---
class QueryResponse(BaseModel):
    answers: List[str]

# --- 3. Dummy model logic ---
def model_inference(documents: str, questions: List[str]) -> List[str]:
    # Replace with your real model logic!
    return [f"Fake answer for: {q}" for q in questions]

# --- 4. Bearer token-based authentication ---
bearer_scheme = HTTPBearer()
TOKEN = "5aa05ad358e859e92978582cde20423149f28beb49da7a2bbb487afa8fce1be8"  # Example from your docs

# --- 5. Main endpoint, requiring token ---
@app.post("/hackrx/run", response_model=QueryResponse)
async def run_submission(
    request: QueryRequest,
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)
):
    if credentials.credentials != TOKEN:
        raise HTTPException(status_code=401, detail="Unauthorized")
    answers = model_inference(request.documents, request.questions)
    return QueryResponse(answers=answers)
