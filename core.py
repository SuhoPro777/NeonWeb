import json, time
from typing import Callable, Dict, List, Optional, Any
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading


class Route:
    def __init__(self, method: str, path: str, handler: Callable, middlewares: List[Callable] = None):
        self.method = method
        self.path = path
        self.handler = handler
        self.middlewares = middlewares or []


class Request:
    def __init__(self, method: str, path: str, headers: Dict, body: Any = None, params: Dict = None):
        self.method = method
        self.path = path
        self.headers = headers
        self.body = body
        self.params = params or {}
        self.query: Dict = {}


class Response:
    def __init__(self):
        self.status_code = 200
        self.headers: Dict = {"Content-Type": "application/json"}
        self.body: Any = None

    def json(self, data: Any, status: int = 200) -> 'Response':
        self.status_code = status
        self.body = data
        return self

    def text(self, data: str, status: int = 200) -> 'Response':
        self.headers["Content-Type"] = "text/plain"
        self.status_code = status
        self.body = data
        return self

    def status(self, code: int) -> 'Response':
        self.status_code = code
        return self


class NeonWeb:
    """Powerful web backend framework."""

    def __init__(self, host: str = "0.0.0.0", port: int = 8000):
        self.host = host
        self.port = port
        self._routes: List[Route] = []
        self._middleware: List[Callable] = []
        self._error_handlers: Dict[int, Callable] = {}

    def get(self, path: str, middlewares: List[Callable] = None):
        def decorator(f):
            self._routes.append(Route("GET", path, f, middlewares))
            return f
        return decorator

    def post(self, path: str, middlewares: List[Callable] = None):
        def decorator(f):
            self._routes.append(Route("POST", path, f, middlewares))
            return f
        return decorator

    def put(self, path: str, middlewares: List[Callable] = None):
        def decorator(f):
            self._routes.append(Route("PUT", path, f, middlewares))
            return f
        return decorator

    def delete(self, path: str, middlewares: List[Callable] = None):
        def decorator(f):
            self._routes.append(Route("DELETE", path, f, middlewares))
            return f
        return decorator

    def use(self, middleware: Callable) -> 'NeonWeb':
        self._middleware.append(middleware)
        return self

    def match(self, method: str, path: str) -> Optional[Route]:
        for route in self._routes:
            if route.method == method and route.path == path:
                return route
        return None

    def handle(self, method: str, path: str, headers: Dict = None, body: Any = None) -> Response:
        req = Request(method, path, headers or {}, body)
        res = Response()
        route = self.match(method, path)
        if not route:
            return res.json({"error": "Not Found", "path": path}, 404)
        try:
            result = route.handler(req, res)
            return result or res
        except Exception as e:
            return res.json({"error": str(e)}, 500)

    def routes(self) -> List[Dict]:
        return [{"method": r.method, "path": r.path} for r in self._routes]

    def info(self) -> Dict:
        return {"host": self.host, "port": self.port, "routes": len(self._routes), "middleware": len(self._middleware)}
