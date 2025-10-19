from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime

class ModelType(str, Enum):
    GPT4_O="gpt-4o"
    GPT4_O_MINI = "gpt-4o-mini"

class QueryInput(BaseModel):
    query:str
    session_id: str =Field(default=None)
    model: ModelType = Field(default=ModelType.GPT4_O_MINI)

class QueryResponse(BaseModel):
    session_id: str
    answer: str
    model: ModelType

class DocumentInfo(BaseModel):
    id: int
    filename: str
    upload_timestamp: datetime

class DeleteFileRequest(BaseModel):
    file_id: int

