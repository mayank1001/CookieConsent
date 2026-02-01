import requests
import sys
import json
from datetime import datetime

class CookieConsentAPITester:
    def __init__(self, base_url="https://crunchy-bites-6.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []

    def log_test(self, name, success, details=""):
        """Log test result"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
            print(f"✅ {name} - PASSED")
        else:
            print(f"❌ {name} - FAILED: {details}")
        
        self.test_results.append({
            "test": name,
            "success": success,
            "details": details
        })

    def test_root_endpoint(self):
        """Test the root API endpoint"""
        try:
            response = requests.get(f"{self.api_url}/", timeout=10)
            success = response.status_code == 200 and "Hello World" in response.json().get("message", "")
            self.log_test("Root API Endpoint", success, f"Status: {response.status_code}")
            return success
        except Exception as e:
            self.log_test("Root API Endpoint", False, str(e))
            return False

    def test_save_cookie_consent(self):
        """Test saving cookie consent preferences"""
        test_data = {
            "preferences": {
                "essential": True,
                "analytics": True,
                "marketing": False
            },
            "user_id": "test_user_123",
            "session_id": "session_456"
        }
        
        try:
            response = requests.post(
                f"{self.api_url}/cookie-consent",
                json=test_data,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            success = response.status_code == 200
            if success:
                data = response.json()
                # Verify response structure
                required_fields = ["id", "preferences", "timestamp"]
                for field in required_fields:
                    if field not in data:
                        success = False
                        break
                
                # Verify preferences are saved correctly
                if success and data["preferences"] != test_data["preferences"]:
                    success = False
            
            self.log_test("Save Cookie Consent", success, f"Status: {response.status_code}")
            return success, response.json() if success else {}
            
        except Exception as e:
            self.log_test("Save Cookie Consent", False, str(e))
            return False, {}

    def test_save_consent_accept_all(self):
        """Test saving 'Accept All' consent"""
        test_data = {
            "preferences": {
                "essential": True,
                "analytics": True,
                "marketing": True
            }
        }
        
        try:
            response = requests.post(
                f"{self.api_url}/cookie-consent",
                json=test_data,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            success = response.status_code == 200
            self.log_test("Save Accept All Consent", success, f"Status: {response.status_code}")
            return success
            
        except Exception as e:
            self.log_test("Save Accept All Consent", False, str(e))
            return False

    def test_save_consent_reject_all(self):
        """Test saving 'Reject All' consent (essential only)"""
        test_data = {
            "preferences": {
                "essential": True,
                "analytics": False,
                "marketing": False
            }
        }
        
        try:
            response = requests.post(
                f"{self.api_url}/cookie-consent",
                json=test_data,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            success = response.status_code == 200
            self.log_test("Save Reject All Consent", success, f"Status: {response.status_code}")
            return success
            
        except Exception as e:
            self.log_test("Save Reject All Consent", False, str(e))
            return False

    def test_get_consent_stats(self):
        """Test getting cookie consent statistics"""
        try:
            response = requests.get(f"{self.api_url}/cookie-consent/stats", timeout=10)
            
            success = response.status_code == 200
            if success:
                data = response.json()
                # Verify response structure
                required_fields = ["total_consents", "analytics_acceptance_rate", "marketing_acceptance_rate"]
                for field in required_fields:
                    if field not in data:
                        success = False
                        break
                
                # Verify data types
                if success:
                    if not isinstance(data["total_consents"], int):
                        success = False
                    if not isinstance(data["analytics_acceptance_rate"], (int, float)):
                        success = False
                    if not isinstance(data["marketing_acceptance_rate"], (int, float)):
                        success = False
            
            self.log_test("Get Consent Statistics", success, f"Status: {response.status_code}")
            return success, response.json() if success else {}
            
        except Exception as e:
            self.log_test("Get Consent Statistics", False, str(e))
            return False, {}

    def test_invalid_consent_data(self):
        """Test API with invalid consent data"""
        invalid_data = {
            "preferences": "invalid_format"  # Should be dict, not string
        }
        
        try:
            response = requests.post(
                f"{self.api_url}/cookie-consent",
                json=invalid_data,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            # Should return 422 for validation error
            success = response.status_code == 422
            self.log_test("Invalid Consent Data Validation", success, f"Status: {response.status_code}")
            return success
            
        except Exception as e:
            self.log_test("Invalid Consent Data Validation", False, str(e))
            return False

    def run_all_tests(self):
        """Run all backend API tests"""
        print("🚀 Starting Cookie Consent Backend API Tests")
        print("=" * 50)
        
        # Test basic connectivity
        if not self.test_root_endpoint():
            print("❌ Root endpoint failed - stopping tests")
            return False
        
        # Test cookie consent endpoints
        self.test_save_cookie_consent()
        self.test_save_consent_accept_all()
        self.test_save_consent_reject_all()
        self.test_get_consent_stats()
        self.test_invalid_consent_data()
        
        # Print summary
        print("\n" + "=" * 50)
        print(f"📊 Backend Tests Summary: {self.tests_passed}/{self.tests_run} passed")
        
        if self.tests_passed == self.tests_run:
            print("🎉 All backend tests passed!")
            return True
        else:
            print("⚠️  Some backend tests failed")
            return False

def main():
    tester = CookieConsentAPITester()
    success = tester.run_all_tests()
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())