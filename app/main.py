from fastapi import FastAPI
from fastapi.security import APIKeyHeader
from app.routes import router
from app.middleware import (AuthenticationMiddleware,LoggingMiddleware,CustomHeaderMiddleware)
import uvicorn

# Swagger ke liye API Key scheme
api_key_scheme = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)

#main obj
app = FastAPI(
    title="Number Guessing Game API",
    description="Number Guessing Game API with Middleware & Status Code",
)

# first middleware
app.add_middleware(AuthenticationMiddleware)

#second middleware
app.add_middleware(LoggingMiddleware)

#third middleware
app.add_middleware(CustomHeaderMiddleware)

#routing
app.include_router(router)