from starlette.middleware.base import BaseHTTPMiddleware
import time
import uuid
import contextvars


request_id_var = contextvars.ContextVar("request_id", default=None)
class PulsetraceMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        
        
        token = request_id_var.set(str(uuid.uuid4()))
        
        start_time = time.perf_counter()
        response = await call_next(request)
        process_time = time.perf_counter() - start_time
        response.headers["X-Process-Time"] = str(process_time)
        response.headers["X-Request-ID"] = request_id_var.get()
        request_id_var.reset(token)
        return response
        
        

        