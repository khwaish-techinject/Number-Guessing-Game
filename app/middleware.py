import time
from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from app.loggers import logger

class AuthenticationMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):

        # Swagger docs ko allow without API key
        if request.url.path in ["/docs", "/openapi.json"]:
            return await call_next(request)
        api_key = request.headers.get("X-API-Key")
        if not api_key:
            return JSONResponse(
                status_code=401,
                content={"detail": "X-API-Key missing"}
            )
        response = await call_next(request)
        return response
            
class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        response = await call_next(request)
        process_time = (time.time() - start_time) * 1000
        logger.info(
            f"{request.method} {request.url.path} "
            f"- {response.status_code} "
            f"- {process_time:.2f}ms"
        )
        return response
 
class CustomHeaderMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        response.headers["App-Name"] = "Number Guessing Game API"
        return response

 
# class AuthenticationMiddleware(BaseHTTPMiddleware):
#     async def dispatch(self, request: Request, call_next):
#         # Swagge ko allow karna
#         if request.url.path in public_paths:
#             return await call_next(request)

#         api_key = request.headers.get("X-API-Key")

#         if api_key != "secret123":
#             logger.warning(
#                 f"Unauthorized access to {request.url.path}"
#             )
#         return await call_next(request)



