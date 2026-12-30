from pydantic import BaseModel, ConfigDict, Field
from typing import Annotated

class NoteBase(BaseModel):
    # title: str = Field(..., min_length=1, max_length=120)
    title: Annotated[str, Field(min_length=1, max_length=120)]
    body: str = ""

class NoteCreate(NoteBase):
    pass

class NoteRead(NoteBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
    