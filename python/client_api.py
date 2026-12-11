import requests
import urllib3
#silence self signed cert warning
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

BASE_URL = "https://localhost:6767"
HTTP_OK = 200
HTTP_UNAUTHORIZED = 401
HTTP_FORBIDDEN = 403
HTTP_NOT_FOUND = 404
HTTP_BAD_REQUEST = 400
TOKEN_PREFIX = "token= "
#env vars
TEST_USERNAME : str | None = "alice"
TEST_PASSWORD : str | None = "password123"

def print_status_code(_status : int):
    if _status == HTTP_UNAUTHORIZED:
        print("UNAUTHORIZED")
    elif _status == HTTP_FORBIDDEN:
        print("FORBIDDEN")
    elif _status == HTTP_NOT_FOUND:
        print("NOT FOUND")
    elif _status == HTTP_OK:
        print("OK")
    elif _status == HTTP_BAD_REQUEST:
        print("Bad Request")
def create_account(username: str, password: str) -> None | int:
    response = requests.post(url=f"{BASE_URL}/register",
                             data={"username": username, "password": password},
                             verify=False
                             )
    print(response.text)
    print(response.status_code)
    return response.status_code

def delete_account(username: str, token: str) -> None | int:
    response = requests.post(url=f"{BASE_URL}/delete",
                             verify=False,
                             headers={"Authorization": token},
                             data={"username": username})
    print(f"delete response:{response.text}")
    print_status_code(response.status_code)
    return response.status_code
def login(_username: str = "alice", _password: str = "mypassword123") -> str | None:
    response = requests.post(
        url =f"{BASE_URL}/login",
        data={"username": _username, "password": _password},
        verify=False,
    )
    print(f"login response:{response.text}")
    print_status_code(response.status_code)


    is_response_ok = response.status_code == HTTP_OK
    token_prefix_exist = TOKEN_PREFIX in response.text

    if is_response_ok and token_prefix_exist:
        response_split = response.text.split(TOKEN_PREFIX, maxsplit=1)
        session_token = response_split[1].strip()
        return session_token
    return None
def me(_token: str ) -> None | int:
    response = requests.post(
        url=f"{BASE_URL}/me",
        verify=False,
        headers= {"Authorization": _token},
    )
    print(f"me response:{response.text}")
    print_status_code(response.status_code)
    return response.status_code

def logout(_token: str) -> None | int:
    response = requests.post(
        url=f"{BASE_URL}/logout",
        verify=False,
        headers= {"Authorization": _token},
    )
    print(f"logout response:{response.status_code}")
    print_status_code(response.status_code)
    return response.status_code

