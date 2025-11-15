from sqlalchemy import Column, Integer, String
from app.data.database import Base

class Source(Base):
    __tablename__ = "sources"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    base_url = Column(String)
    rss_url = Column(String, unique=True)
    type = Column(String)
