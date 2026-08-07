from pydantic import BaseModel, Field


class AddMarkDTO(BaseModel):
    mark: int = Field(ge=2,le=5)
    user_id: str

class MarksEntity(BaseModel):
    mark_id:str
    mark:int
    class_id:str
    school_id: str
