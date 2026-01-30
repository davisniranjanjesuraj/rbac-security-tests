import requests
from api.auth_client import login
from api.protected_endpoints import get_admin_dashboard
from utils.config import BASE_URL, ROLES

def test_ops_cannot_approve_loan():
    token = login(**ROLES["ops"])
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.post(f"{BASE_URL}/loan/approve", headers=headers)
    assert response.status_code == 403
