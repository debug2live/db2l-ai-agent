"""
Test client for DB2L AI Agent API
Example usage of the FastAPI endpoints
"""

import requests
import json
import time

# API base URL
BASE_URL = "http://localhost:8000"

def test_health():
    """Test the health endpoint"""
    print("🔍 Testing health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def test_root():
    """Test the root endpoint"""
    print("\n🔍 Testing root endpoint...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def test_experts():
    """Test the experts endpoint"""
    print("\n🔍 Testing experts endpoint...")
    response = requests.get(f"{BASE_URL}/experts")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def test_query(message: str, session_id: str = None):
    """Test the query endpoint"""
    print(f"\n🔍 Testing query: {message}")
    
    payload = {"message": message}
    if session_id:
        payload["session_id"] = session_id
    
    response = requests.post(
        f"{BASE_URL}/query",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Response: {data['response']}")
        print(f"Processing time: {data['processing_time_ms']}ms")
        print(f"Timestamp: {data['timestamp']}")
    else:
        print(f"Error: {response.text}")

def main():
    """Run all tests"""
    print("🚀 Starting API tests for DB2L AI Agent")
    print("=" * 50)
    
    # Test basic endpoints
    test_root()
    
    # Check if API is healthy
    if not test_health():
        print("❌ API is not healthy. Make sure the server is running.")
        return
    
    test_experts()
    
    # Test different types of queries
    test_queries = [
        "Hello, how are you?",
        "My Kubernetes pod keeps crashing, help!",
        "I need help with AWS S3 bucket policies",
        "Jenkins pipeline is failing, what should I do?",
        "Python API is running slowly, who can help?",
        "Need assistance with on-premise server issues"
    ]
    
    for i, query in enumerate(test_queries):
        test_query(query, f"session-{i}")
        time.sleep(1)  # Small delay between requests
    
    print("\n✅ All tests completed!")

if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API. Make sure the server is running:")
        print("   python api.py")
    except KeyboardInterrupt:
        print("\n👋 Tests interrupted by user")