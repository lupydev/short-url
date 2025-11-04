from fastapi import APIRouter, HTTPException, status

from app.core.db import SessionDep
from app.model.url import URL, URLRequest
from app.utils.short_url import create_url
from fastapi.responses import RedirectResponse

router = APIRouter()


@router.post("/shorten/", status_code=status.HTTP_201_CREATED, response_model=URL)
async def shorten_url(url: URLRequest, db: SessionDep):
    if not url.original_url.startswith("http"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid URL format"
        )

    return create_url(url, db)


@router.get("/{short_url}")
async def get_original_url(short_url: str, db: SessionDep):

    redirect_url = db.get(URL, short_url)
    if not redirect_url:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Short URL not found"
        )

    return RedirectResponse(
        url=redirect_url.original_url, status_code=status.HTTP_302_FOUND
    )
