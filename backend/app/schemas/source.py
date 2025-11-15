from pydantic import BaseModel

class SourceBase(BaseModel):
    name: str
    base_url: str
    rss_url: str
    type: str

class SourceCreate(SourceBase):
    pass

class Source(SourceBase):
    id: int

    class Config:
        from_attributes = True
