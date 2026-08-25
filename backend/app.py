from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CaseData(BaseModel):
    species: str
    ageGroup: str
    symptoms: list[str]
    numSick: int
    numDead: int
    language: str = "en"


@app.post("/assess")
def assess(case: CaseData):

    # ---------- AMHARIC MODE ----------
    if case.language == "am":

        risk = "መካከለኛ አደጋ"

        if (
            case.numDead > 0
            or "Sudden Death" in case.symptoms
            or "Respiratory Signs" in case.symptoms
        ):
            risk = "ከፍተኛ አደጋ"

        return {
            "response": f"""
የአደጋ ደረጃ: {risk}

ሊሆን የሚችል በሽታ:
የጨጓራና አንጀት በሽታ ወይም ተላላፊ የእንስሳት በሽታ

እርምጃ:
የታመመውን እንስሳ ለይ፣ ንጹህ ውሃ ስጥ፣ በቅርብ ተከታተል።

ምክንያት:
የታዩት ምልክቶች በፍጥነት ሊባባሱ ስለሚችሉ ቅድመ ጥንቃቄ ያስፈልጋል።
"""
        }

    # ---------- ENGLISH MODE ----------
    prompt = f"""
You are AwoVet Offline, an AI livestock health assistant.

Species: {case.species}
Age Group: {case.ageGroup}
Symptoms: {", ".join(case.symptoms)}
Number Sick: {case.numSick}
Number Dead: {case.numDead}

Return ONLY:

Risk Level:
Possible Disease:
Action:
Reason:

Maximum 60 words.
Simple field advice.
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "phi3:mini",
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.2,
                    "num_predict": 80
                }
            }
        )

        data = response.json()

        return {
            "response": data.get("response", "No response generated")
        }

    except Exception as e:
        return {
            "response": f"Error: {str(e)}"
        }