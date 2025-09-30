import requests

# Sample public API
url = "https://jsonplaceholder.typicode.com/posts/1"

def test_api_status():
    response = requests.get(url)
    assert response.status_code == 200
    print("✅ Status Code Test Passed")

def test_api_json():
    response = requests.get(url)
    data = response.json()
    assert "userId" in data
    assert "title" in data
    print("✅ JSON Structure Test Passed")

if __name__ == "__main__":
    test_api_status()
    test_api_json()
    print("All API tests passed successfully!")
