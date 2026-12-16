from fastapi import APIRouter
from pydantic import BaseModel, Field


class PostRequest(BaseModel):
  main_topic: str = Field(
    description="primary topic that the LinkedIn post will talk about"
  )
  description: str


router = APIRouter(prefix="/post", tags=["post"])


@router.post("/start")
def start_post_creation(post_req: PostRequest):
  # start conversation use case

  pass
