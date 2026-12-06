from app.db.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

class ShortURL(Base):
    __tablename__="shorturls"

    id: Mapped[int] = mapped_column(primary_key=True)
    short_url: Mapped[str] = mapped_column(String, index=True)
    long_url: Mapped[str] = mapped_column(String, index=True)
