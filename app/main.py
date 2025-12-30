from contextlib import contextmanager

from fastapi import FastAPI

from .core.config import DEV_MODE, logger


@contextmanager
async def lifespan(app: FastAPI):
    # startup'
    logger.info("Server started")
    yield
    # shutdown

app = FastAPI()

@app.get("/root")
def root():
    return {"message": f"DEV_MODE is {DEV_MODE}"}
