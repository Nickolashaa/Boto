import logging
import random
import sqlite3
import string

logger = logging.getLogger("shortener")

CODE_LENGTH = 6
CODE_ALPHABET = string.ascii_letters + string.digits


class LinkService:
    def __init__(self, conn: sqlite3.Connection):
        self._conn = conn

    @staticmethod
    def _generate_code(length: int = CODE_LENGTH) -> str:
        return "".join(random.choices(CODE_ALPHABET, k=length))

    def create_short_link(self, url: str) -> str:
        row = self._conn.execute("SELECT code FROM links WHERE url = ?", (url,)).fetchone()
        if row:
            logger.info("URL already exists, returning existing code=%s url=%s", row["code"], url)
            return row["code"]

        for _ in range(10):
            code = self._generate_code()
            exists = self._conn.execute("SELECT 1 FROM links WHERE code = ?", (code,)).fetchone()
            if not exists:
                break
        else:
            logger.error("Failed to generate unique code after 10 attempts")
            raise RuntimeError("Could not generate unique code")

        self._conn.execute("INSERT INTO links (code, url) VALUES (?, ?)", (code, url))
        self._conn.commit()
        logger.info("Created short link code=%s url=%s", code, url)
        return code

    def get_url_by_code(self, code: str) -> str | None:
        row = self._conn.execute("SELECT url FROM links WHERE code = ?", (code,)).fetchone()
        if not row:
            logger.warning("Code not found: %s", code)
            return None

        self._conn.execute("UPDATE links SET clicks = clicks + 1 WHERE code = ?", (code,))
        self._conn.commit()
        logger.info("Redirecting code=%s to url=%s (clicks+1)", code, row["url"])
        return row["url"]

    def get_stats(self, code: str) -> dict | None:
        row = self._conn.execute(
            "SELECT code, url, clicks, created_at FROM links WHERE code = ?", (code,)
        ).fetchone()
        if not row:
            logger.warning("Stats requested for unknown code: %s", code)
            return None
        logger.info("Stats for code=%s: clicks=%d", code, row["clicks"])
        return dict(row)
