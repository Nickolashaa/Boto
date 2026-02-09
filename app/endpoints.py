from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse

from app.dependencies import get_link_service
from app.schemas import LinkStats, ShortenRequest, ShortenResponse
from app.services import LinkService

router = APIRouter()


@router.post("/shortgen", response_model=ShortenResponse)
def shorten(
    body: ShortenRequest,
    request: Request,
    service: LinkService = Depends(get_link_service),
):
    url = str(body.url)
    try:
        code = service.create_short_link(url)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

    base_url = str(request.base_url).rstrip("/")
    return ShortenResponse(short_url=f"{base_url}/{code}", code=code)


@router.get("/{code}/stats", response_model=LinkStats)
def stats(
    code: str,
    service: LinkService = Depends(get_link_service),
):
    data = service.get_stats(code)
    if not data:
        raise HTTPException(status_code=404, detail="Short link not found")
    return data


@router.get("/{code}")
def redirect(
    code: str,
    service: LinkService = Depends(get_link_service),
):
    url = service.get_url_by_code(code)
    if not url:
        raise HTTPException(status_code=404, detail="Short link not found")
    return RedirectResponse(url=url, status_code=307)
