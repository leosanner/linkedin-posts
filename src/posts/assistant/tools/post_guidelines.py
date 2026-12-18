from langchain.tools import tool
from pydantic import BaseModel
from pathlib import Path
import json

POST_FILE = "post_guide.json"
FOLDER_NAME = "assets"
FOLDER = Path(__file__).parent.parent.parent.parent / FOLDER_NAME
FILE_DIR = FOLDER / POST_FILE

class PostGuidelines(BaseModel):
  hook: str


def load_post_guidelines() -> PostGuidelines:
  with open(FILE_DIR, "r", encoding="utf-8") as file:
    content:dict = json.load(file)

  return PostGuidelines(
    hook=content.get("hook")
  )


@tool
def get_post_guidelines() -> PostGuidelines:

  return load_post_guidelines()


postt_guidelines_tools = [get_post_guidelines]
