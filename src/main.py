from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

from src.posts.index import router


app = FastAPI()
app.include_router(router=router)


@app.get("/health")
def health():
  return {"status": "ok"}
