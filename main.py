import uvicorn
from fastapi import FastAPI

from controllers.main import api_router

app = FastAPI()

app.include_router(api_router)

uvicorn.run(app, host="0.0.0.0", port=8000, timeout_keep_alive=240)
