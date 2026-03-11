from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import os

from app.api import chat, website
from app.config import settings

app = FastAPI(title="GenAI Platform")

# ensure folder exists
os.makedirs(settings.GENERATED_FOLDER, exist_ok=True)

app.include_router(chat.router)
app.include_router(website.router)

app.mount(
    "/sites",
    StaticFiles(directory=settings.GENERATED_FOLDER),
    name="sites"
)

app.mount(
    "/",
    StaticFiles(directory="static", html=True),
    name="static"
)