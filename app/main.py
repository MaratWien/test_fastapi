import time

import uvicorn
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend
from redis import asyncio as aioredis

from app.bookings.router import router as router_bookings
from app.hotels.router import router as router_hotels
from app.images.router import router as router_image
from app.pages.router import router as router_pages
from app.users.router import router_auth, router_users
from app.logger import logger

import sentry_sdk


sentry_sdk.init(
    dsn="https://3e12cb5fbeaf5c744e34ee9d441da0f4@o4506968571117568.ingest.us.sentry.io/4506968573607936",
    traces_sample_rate=1.0,
    profiles_sample_rate=1.0,
)


app = FastAPI()

app.mount("/static", StaticFiles(directory="app/static"), "static")

app.include_router(router_users)
app.include_router(router_bookings)
app.include_router(router_hotels)
app.include_router(router_auth)

app.include_router(router_pages)
app.include_router(router_image)

origins = [
    "hhtp://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS", "DELETE", "PATCH", "PUT"],
    allow_headers=["Content-Type", "Set-Cookie", "Access-Control-Allow-Headers", "Access-Control-Allow-Origin",
                   "Authorization"],
)


# @app.on_event("startup")
# async def startup():
#     redis = aioredis.from_url("redis://127.0.0.1:6379", encoding="utf-8", decode_response=True)
#     FastAPICache.init(RedisBackend(redis), prefix="fastapi-cache")

@app.middleware("http")
async def add_process_time_handler(request: Request, call_next):
    star_time = time.time()
    response = await call_next(request)
    process_time = time.time() - star_time
    logger.info("Request execution time", extra={
        "process_time": round(process_time, 4)
    })
    return response


if __name__ == '__main__':
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
