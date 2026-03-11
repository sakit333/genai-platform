from fastapi import APIRouter
from app.services.llm_service import generate
from app.models.schemas import ChatRequest

router = APIRouter(prefix="/chat")

@router.post("/")
def chat(data: ChatRequest):

    result = generate(data.prompt)

    return {"response": result}