from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

# Base model for the image data being stored
class ImageBase(BaseModel):
    sha256: str = Field(..., max_length=64)
    original_filename: str = Field(..., max_length=255)
    mime_type: str = Field(..., max_length=50)
    ext: str = Field(..., max_length=10)
    size_bytes: int
    width: Optional[int] = None
    height: Optional[int] = None
    stored_path: str = Field(..., max_length=500)

# Model for the API response after a successful upload or fetch
class ImageOut(ImageBase):
    id: int
    created_at: datetime
    
    class Config:
        # Enables conversion from SQLAlchemy ORM objects
        from_attributes = True

# Model for the image search results returned by the /search endpoints
class SearchResult(BaseModel):
    id: int
    score: float
    filename: str
    mime_type: str
    url: str