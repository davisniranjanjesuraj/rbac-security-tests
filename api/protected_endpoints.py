import requests

BASE_URL = "http://127.0.0.1:5000/"

def get_admin_dashboard(token):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    return requests.get(
        f"{BASE_URL}/admin/dashboard",
        headers=headers
    )


def get_customer_profile(token):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    return requests.get(
        f"{BASE_URL}/customer/profile",
        headers=headers
    )
