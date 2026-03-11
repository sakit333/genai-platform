from fastapi import APIRouter
from app.services.website_generator import build_site
from app.models.schemas import WebsiteRequest

router = APIRouter(prefix="/website")

@router.post("/generate")
def generate(data: WebsiteRequest):

    site_id = build_site(data.prompt)

    return {
        "preview_url": f"/sites/{site_id}/index.html"
    }