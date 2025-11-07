
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
import os
import openai
from dotenv import load_dotenv
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
openai.api_key = OPENAI_API_KEY

router = APIRouter()

class AgentQuery(BaseModel):
    message: str
    context: dict = {}

@router.post("/query")
async def query_agent(q: AgentQuery):
    if not OPENAI_API_KEY:
        raise HTTPException(status_code=500, detail="OPENAI_API_KEY not configured")
    # Basic proxy to OpenAI ChatCompletion (example)
    try:
        resp = openai.ChatCompletion.create(
            model="gpt-5",
            messages=[
                {"role":"system", "content":"أنت وكيل محاسبي مخصص لنظام محاسبة شركات السفر والسياحة. تجاوب بالعربية أو الإنجليزية حسب الطلب."},
                {"role":"user", "content": q.message}
            ],
            max_tokens=800
        )
        content = resp["choices"][0]["message"]["content"]
        return {"reply": content}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
