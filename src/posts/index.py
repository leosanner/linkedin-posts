from fastapi import APIRouter
from pydantic import BaseModel, Field
from src.posts.assistant.agent import agent
from typing import Any
from langchain.messages import HumanMessage


class PostRequest(BaseModel):
  main_topic: str = Field(
    description="primary topic that the LinkedIn post will talk about"
  )
  description: str

class PostResponse(BaseModel):
  model_response: dict[str, Any] | Any


router = APIRouter(prefix="/post", tags=["post"])

@router.post("/start")
def start_post_creation(post_req: PostRequest):

  message = {
    "messages" : [
      HumanMessage(content=post_req.description)
    ]
  }

  response = agent.invoke(message)

  return PostResponse(
    model_response=response
  )

