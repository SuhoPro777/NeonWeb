# NeonWeb 🌐

Web backend uchun juda kuchli framework kutubxona.

## Kalit so'zlar
`web`, `backend`, `route`, `get`, `post`, `put`, `delete`, `middleware`, `request`, `response`

## O'rnatish
```bash
pip install https://github.com/SuhoPro777/NeonWeb.git
```

## Ishlatish

```python
from NeonWeb import NeonWeb

app = NeonWeb(host="0.0.0.0", port=8000)

@app.get("/")
def index(req, res):
    return res.json({"message": "NeonWeb ishlayapti!", "version": "1.0"})

@app.get("/users")
def get_users(req, res):
    users = [{"id": 1, "name": "Ali"}, {"id": 2, "name": "Vali"}]
    return res.json(users)

@app.post("/users")
def create_user(req, res):
    return res.json({"id": 3, "created": True}, status=201)

print(f"Yo'llar: {app.routes()}")
result = app.handle("GET", "/users")
print(result.body)
```

## Real misol

```python
from NeonWeb import NeonWeb

app = NeonWeb(port=5000)

def auth_middleware(req, res):
    if not req.headers.get("Authorization"):
        return res.json({"error": "Unauthorized"}, 401)

@app.get("/api/health")
def health(req, res):
    return res.json({"status": "ok", "uptime": "100%"})

@app.post("/api/login", middlewares=[])
def login(req, res):
    return res.json({"token": "jwt_token_here", "user": "admin"})

@app.get("/api/dashboard", middlewares=[auth_middleware])
def dashboard(req, res):
    return res.json({"data": "Muhim ma'lumotlar"})

print(app.info())
for r in app.routes():
    print(f"  {r['method']} {r['path']}")
```
