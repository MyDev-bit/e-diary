from pydantic import BaseModel


class LikesEntity(BaseModel):
    user_id: str
    post_id: str
    like_count: int
