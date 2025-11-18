# Prueba básica de listado de usuarios
from fastapi.testclient import TestClient
from app.main import app
 
client = TestClient(app)
 
def test_create_category():
   res = client.post("/category/", json={"name": "work", "description": "Tasks"})
   assert res.status_code == 200 or res.status_code == 201