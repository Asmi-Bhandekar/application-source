
import requests
import sys

BASE_URL = "http://127.0.0.1:5000"

def test_home():
    response = requests.get(f"{BASE_URL}/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to the application!"
    print("PASS: Home endpoint is working")


def test_health():
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    print("PASS: Health endpoint is working")


def test_calculate():
    response = requests.get(
        f"{BASE_URL}/calculate",
        params={"price": 100, "quantity": 5}
    )
    assert response.status_code == 200
    assert response.json()["total"] == 500
    print("PASS: Calculation endpoint is working")


def test_invalid_input():
    response = requests.get(
        f"{BASE_URL}/calculate",
        params={"price": "abc", "quantity": 5}
    )
    assert response.status_code == 400
    print("PASS: Invalid input is handled correctly")


if __name__ == "__main__":
    try:
        test_home()
        test_health()
        test_calculate()
        test_invalid_input()

        print("\nAll application tests passed!")

    except Exception as error:
        print(f"\nTEST FAILED: {error}")
        sys.exit(1)
