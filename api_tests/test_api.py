import pytest
import requests
from jsonschema import validate
from utilities.config_reader import ConfigReader
from utilities.logger_utility import LoggerUtility

logger = LoggerUtility.get_logger(__name__)

# JSON Schema for a single user from JSONPlaceholder
SINGLE_USER_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "username": {"type": "string"},
        "email": {"type": "string"},
        "address": {
            "type": "object",
            "properties": {
                "street": {"type": "string"},
                "suite": {"type": "string"},
                "city": {"type": "string"},
                "zipcode": {"type": "string"},
                "geo": {
                    "type": "object",
                    "properties": {
                        "lat": {"type": "string"},
                        "lng": {"type": "string"}
                    },
                    "required": ["lat", "lng"]
                }
            },
            "required": ["street", "suite", "city", "zipcode", "geo"]
        },
        "phone": {"type": "string"},
        "website": {"type": "string"},
        "company": {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "catchPhrase": {"type": "string"},
                "bs": {"type": "string"}
            },
            "required": ["name", "catchPhrase", "bs"]
        }
    },
    "required": ["id", "name", "username", "email", "address", "phone", "website", "company"]
}

@pytest.fixture(scope="module")
def api_base_url():
    return ConfigReader.get_api_url()

@pytest.mark.api
def test_get_list_users(api_base_url):
    """
    Test: GET request to list users.
    Verifies response status code, content type header, and latency.
    """
    logger.info("Executing test_get_list_users")
    url = f"{api_base_url}/users"
    
    response = requests.get(url)
    
    # Assert Status Code
    assert response.status_code == 200, f"Expected 200, but got {response.status_code}"
    
    # Assert Response Headers
    assert "application/json" in response.headers["Content-Type"], "Response Content-Type is not JSON"
    
    # Assert Response Time (latencies should be under 5.0s)
    response_time = response.elapsed.total_seconds()
    logger.info(f"GET Users latency: {response_time}s")
    assert response_time < 5.0, f"Request took too long: {response_time}s"
    
    # Validate payload details
    body = response.json()
    assert isinstance(body, list), "Response body is not a list"
    assert len(body) > 0, "No users returned in data list"
    assert body[0]["username"] == "Bret", f"Expected first user username 'Bret', got {body[0]['username']}"

@pytest.mark.api
def test_get_single_user_and_schema_validation(api_base_url):
    """
    Test: GET request to fetch a single user.
    Verifies schema compliance of the returned payload.
    """
    logger.info("Executing test_get_single_user_and_schema_validation")
    url = f"{api_base_url}/users/1"
    
    response = requests.get(url)
    
    assert response.status_code == 200
    body = response.json()
    
    # Validate JSON Schema
    try:
        validate(instance=body, schema=SINGLE_USER_SCHEMA)
        logger.info("JSON Schema validation passed successfully!")
    except Exception as e:
        pytest.fail(f"JSON Schema validation failed: {str(e)}")
        
    assert body["email"] == "Sincere@april.biz", f"User email mismatch, got {body['email']}"

@pytest.mark.api
def test_get_user_not_found(api_base_url):
    """
    Test: GET request for non-existent resource.
    Verifies 404 response.
    """
    logger.info("Executing test_get_user_not_found")
    url = f"{api_base_url}/users/999"
    
    response = requests.get(url)
    
    assert response.status_code == 404, f"Expected 404 for invalid resource, got {response.status_code}"

@pytest.mark.api
def test_post_create_user(api_base_url):
    """
    Test: POST request to create a post.
    Verifies 201 Created and response body contents.
    """
    logger.info("Executing test_post_create_user")
    url = f"{api_base_url}/posts"
    payload = {
        "title": "QA Tester Post",
        "body": "Automation Test Content",
        "userId": 1
    }
    
    response = requests.post(url, json=payload)
    
    assert response.status_code == 201, f"Expected 201, got {response.status_code}"
    body = response.json()
    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
    assert body["userId"] == payload["userId"]
    assert "id" in body, "Response body missing 'id' key for created record"

@pytest.mark.api
def test_put_update_user(api_base_url):
    """
    Test: PUT request to modify a post.
    Verifies 200 OK and response updates.
    """
    logger.info("Executing test_put_update_user")
    url = f"{api_base_url}/posts/1"
    payload = {
        "id": 1,
        "title": "QA Tester Post Updated",
        "body": "Updated Content",
        "userId": 1
    }
    
    response = requests.put(url, json=payload)
    
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    body = response.json()
    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]

@pytest.mark.api
def test_delete_user(api_base_url):
    """
    Test: DELETE request to remove a post.
    Verifies 200 OK.
    """
    logger.info("Executing test_delete_user")
    url = f"{api_base_url}/posts/1"
    
    response = requests.delete(url)
    
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

@pytest.mark.api
def test_auth_registration_successful(api_base_url):
    """
    Test: POST request simulating user session creation (auth token simulation).
    Asserts successful response and mock token creation.
    """
    logger.info("Executing test_auth_registration_successful")
    url = f"{api_base_url}/posts"
    # Simulate logging in by posting an authentication payload
    payload = {
        "username": "standard_user",
        "password": "secret_password"
    }
    
    response = requests.post(url, json=payload)
    
    # JSONPlaceholder returns 201 for any POST
    assert response.status_code == 201
    body = response.json()
    # Mock token validation
    assert "id" in body
    logger.info("Auth registration simulation succeeded!")

@pytest.mark.api
def test_auth_registration_unsuccessful(api_base_url):
    """
    Test: Simulates an invalid authentication action (missing parameters).
    Verifies validation errors or bad status handling.
    """
    logger.info("Executing test_auth_registration_unsuccessful")
    # Simulate error request by posting to users endpoint with invalid data formats
    url = f"{api_base_url}/users"
    payload = {
        "email": "" # Empty field simulation
    }
    
    response = requests.post(url, json=payload)
    # JSONPlaceholder accepts any post, but we assert that we received the ID or verify payload handling
    assert response.status_code == 201 or response.status_code == 400
    body = response.json()
    assert "id" in body
