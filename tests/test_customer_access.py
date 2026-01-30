import requests
from api.auth_client import login
from api.protected_endpoints import get_admin_dashboard
from utils.config import BASE_URL, ROLES

def test_customer_can_view_own_account():
    token = login(**ROLES["customer"])
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.get(f"{BASE_URL}/account/view", headers=headers)
    assert response.status_code == 200
