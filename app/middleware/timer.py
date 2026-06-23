import time
from fastapi import Request


async def timing_middleware(request: Request, call_next):
    """统计每个请求从进入应用到生成响应的耗时。"""
    # perf_counter 适合测量短时间间隔，比 time.time 更适合做耗时统计。
    start_time = time.perf_counter()

    # call_next 会把请求继续交给后续中间件和最终路由处理函数。
    response = await call_next(request)

    # 把耗时写进响应头，调用方可以直接从响应里看到接口处理时间。
    response.headers["X-Process-Time"] = f"{time.perf_counter() - start_time:.4f}s"
    # process_time = time.time() - start_time
    # print(f"{request.method} {request.url} {process_time:.4f} seconds")
    return response
