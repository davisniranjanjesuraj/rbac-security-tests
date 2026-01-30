import requests
from api.auth_client import login
from api.protected_endpoints import get_admin_dashboard
from utils.config import BASE_URL, ROLES

def test_rm_cannot_access_admin_dashboard():
    token = login(**ROLES["rm"])
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.get(f"{BASE_URL}/admin/dashboard", headers=headers)
    assert response.status_code == 403
