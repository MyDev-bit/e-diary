from pydantic import BaseModel


class AddMarkDTO(BaseModel):
    mark: int
