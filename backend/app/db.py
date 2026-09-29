from pathlib import Path

from sqlalchemy import MetaData, create_engine, event
from sqlalchemy.engine import make_url
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import ROOT_DIR, settings

# --- 1. Adresi çözümle ---------------------------------------------------
url = make_url(settings.database_url)
is_sqlite = url.drivername.startswith("sqlite")

if is_sqlite and url.database and not Path(url.database).is_absolute():
    db_path = (ROOT_DIR / url.database).resolve()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    url = url.set(database=str(db_path))

# --- 2. Motoru oluştur ---------------------------------------------------
engine = create_engine(
    url,
    connect_args={"check_same_thread": False} if is_sqlite else {},
)

# --- 3. SQLite'ın güvenlik ayarlarını aç ---------------------------------
if is_sqlite:
    @event.listens_for(engine, "connect")
    def _sqlite_pragmas(dbapi_conn, _record):
        cur = dbapi_conn.cursor()
        cur.execute("PRAGMA foreign_keys=ON")
        cur.execute("PRAGMA journal_mode=WAL")
        cur.execute("PRAGMA busy_timeout=5000")
        cur.close()

# --- 4. Oturum fabrikası -------------------------------------------------
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


# --- 5. Tüm tabloların atası ---------------------------------------------
class Base(DeclarativeBase):
    metadata = MetaData(naming_convention={
        "ix": "ix_%(column_0_label)s",
        "uq": "uq_%(table_name)s_%(column_0_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    })


# --- 6. Her istek için bir oturum ----------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()