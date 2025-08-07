import requests

def check_user(email, password):
    try:
        response = requests.get(
            "https://web.socem.plymouth.ac.uk/COMP2001/auth/api/users",
            auth=(email, password)
        )

        if response.status_code == 200:
            return response.json()
        else:
            return None
    except Exception as e:
        print("❌ Auth error:", e)
        return None
