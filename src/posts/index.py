from fastapi import APIRouter
from pydantic import BaseModel, Field
from src.posts.assistant.agent import agent
from typing import Any
from langchain.messages import HumanMessage
import asyncio
from fastapi.responses import StreamingResponse


class PostRequest(BaseModel):
  main_topic: str = Field(
    description="primary topic that the LinkedIn post will talk about"
  )
  description: str

class PostResponse(BaseModel):
  model_response: dict[str, Any] | Any


router = APIRouter(prefix="/post", tags=["post"])

@router.post("/start")
async def start_post_creation(post_req: PostRequest):

  message = {
    "messages" : [
      HumanMessage(content=post_req.description)
    ]
  }

  async def generate():

    async for chunk, metadata in agent.astream(message, stream_mode="messages"):
      for block in chunk.content_blocks:
        if block["type"] == "text":
          yield block["text"]


  return StreamingResponse(
    generate(),
    media_type="text/plain"
  )

