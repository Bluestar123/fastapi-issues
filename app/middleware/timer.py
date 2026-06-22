import time
from fastapi import FastAPI, Request


async def timing_middleware(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    response.headers["X-Process-Time"] = f"{time.perf_counter() - start_time:.4f}s"
    # process_time = time.time() - start_time
    # print(f"{request.method} {request.url} {process_time:.4f} seconds")
    return response
