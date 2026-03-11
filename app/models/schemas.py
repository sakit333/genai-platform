from pydantic import BaseModel

class ChatRequest(BaseModel):
    prompt: str


class WebsiteRequest(BaseModel):
    prompt: str