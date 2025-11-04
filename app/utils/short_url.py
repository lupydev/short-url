from app.core.db import SessionDep
from app.model.url import URL, URLRequest


def create_url(url: URLRequest, db: SessionDep) -> URL:
    short_url = URL(original_url=url.original_url)
    db.add(short_url)
    db.commit()
    db.refresh(short_url)
    return short_url
