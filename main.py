from fastapi import FastAPI
from routers.leaverouter import lrouter

app = FastAPI()

app.include_router(lrouter)
