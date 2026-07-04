from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import time
import uuid

app = FastAPI()

ALLOWED_ORIGIN = "https://dash-eyjt7p.example.com"
EMAIL = "24f2000416@ds.study.iitm.ac.in"   # 🔴 replace this

# Middleware for headers
@app.middleware("http")
async def add_headers(request: Request, call_next):
    start_time = time.time()
    request_id = str(uuid.uuid4())

    response = await call_next(request)

    process_time = time.time() - start_time

    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time"] = str(process_time)

    # CORS handling
    origin = request.headers.get("origin")

    if origin == ALLOWED_ORIGIN:
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Access-Control-Allow-Methods"] = "GET, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "*"

    return response


# Preflight handler
@app.options("/stats")
async def options_handler(request: Request):
    origin = request.headers.get("origin")

    if origin == ALLOWED_ORIGIN:
        response = JSONResponse(content={})
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Access-Control-Allow-Methods"] = "GET, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "*"
        return response

    return JSONResponse(content={})  # no CORS headers


# Main endpoint
@app.get("/stats")
async def get_stats(values: str):
    try:
        nums = list(map(int, values.split(",")))
    except:
        return {"error": "Invalid input"}

    count = len(nums)
    total = sum(nums)
    minimum = min(nums)
    maximum = max(nums)
    mean = total / count

    return {
        "email": EMAIL,
        "count": count,
        "sum": total,
        "min": minimum,
        "max": maximum,
        "mean": mean
    }