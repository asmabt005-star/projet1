import traceback
from fastapi.testclient import TestClient
import main
client = TestClient(main.app, raise_server_exceptions=False)
r = client.get("/dashboard")
print("STATUS:", r.status_code)
print(r.text[:2000])
