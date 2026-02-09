from fastapi import Depends

from app.database import get_db
from app.services import LinkService


def get_link_service(conn=Depends(get_db)) -> LinkService:
    return LinkService(conn)
