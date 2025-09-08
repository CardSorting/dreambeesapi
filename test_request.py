import requests
import json

def test_tunnel():
    url = "https://api.dreambeesart.com/api/v1/health/"
    
    print(f"Testing tunnel at: {url}")
    print("-" * 50)
    
    try:
        response = requests.get(url, timeout=10)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("\n✅ SUCCESS! Tunnel is working correctly!")
        else:
            print(f"\n❌ Error: HTTP {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")

if __name__ == "__main__":
    test_tunnel()
