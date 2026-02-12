# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import re

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextInput(BaseModel):
    text: str

@app.post("/analyze")
async def analyze_text(data: TextInput):
    text = data.text.strip()
    if not text:
        return {"result": "Empty text"}

    # Simple heuristic scoring
    ai_phrases = [
        "as an ai language model", "in conclusion", "overall",
        "furthermore", "it is important to note", "this can be attributed to"
    ]

    ai_score = 0
    # count formal cue words
    if len(re.findall(r"\b(however|therefore|furthermore|moreover)\b", text.lower())) > 3:
        ai_score += 1

    # avg sentence length
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    avg_sentence_length = sum(len(s.split()) for s in sentences) / max(1, len(sentences))
    if avg_sentence_length > 25:
        ai_score += 1

    # presence of AI-style filler phrases
    if any(p in text.lower() for p in ai_phrases):
        ai_score += 1

    if ai_score >= 2:
        result = "AI-generated"
    elif ai_score == 1:
        result = "Human-written & AI-refined"
    else:
        result = "Human-written"

    return {"result": result}
# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import re

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextInput(BaseModel):
    text: str

@app.post("/analyze")
async def analyze_text(data: TextInput):
    text = data.text.strip()
    if not text:
        return {"result": "Empty text"}

    # Simple heuristic scoring
    ai_phrases = [
        "as an ai language model", "in conclusion", "overall",
        "furthermore", "it is important to note", "this can be attributed to"
    ]

    ai_score = 0
    # count formal cue words
    if len(re.findall(r"\b(however|therefore|furthermore|moreover)\b", text.lower())) > 3:
        ai_score += 1

    # avg sentence length
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    avg_sentence_length = sum(len(s.split()) for s in sentences) / max(1, len(sentences))
    if avg_sentence_length > 25:
        ai_score += 1

    # presence of AI-style filler phrases
    if any(p in text.lower() for p in ai_phrases):
        ai_score += 1

    if ai_score >= 2:
        result = "AI-generated"
    elif ai_score == 1:
        result = "Human-written & AI-refined"
    else:
        result = "Human-written"

    return {"result": result}
