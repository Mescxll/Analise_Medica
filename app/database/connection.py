from sqlalchemy import create_engine, text
from app.config.settings import DB_URL


def get_engine():
    return create_engine(DB_URL)


def fetch_data(query: str):
    engine = get_engine()
    with engine.connect() as conn:
        result = conn.execute(text(query))
        return [dict(row._mapping) for row in result]
