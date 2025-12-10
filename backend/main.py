from contextlib import asynccontextmanager

from pydantic import BasModel
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from models import init_db
import requests as rq


@asynccontextmanager
async def lifespan(app_:FastAPI):
    await init_db()
    print('Bot is ready')
    yield #останавливает функцию и при её повторном использовании начинается с того места, где была прервана

app = FastAPI(title="To Do AppIs", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,#для безопасности
    allow_origins=["https://miniapptest-ba82e.web.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/api/tasks/{tg_id}")
async def tasks(tg_id: int):
    user = await rq.add_user(tg_id)