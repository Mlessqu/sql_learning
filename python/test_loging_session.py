import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

BASE_URL = "https://localhost:6767"
HTTP_OK = 200
HTTP_UNAUTHORIZED = 401
HTTP_FORBIDDEN = 403
HTTP_NOT_FOUND = 404
HTTP_BAD_REQUEST = 400
TOKEN_PREFIX = "token= "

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

def login(_username: str = "alice", _password: str = "mypassword123") -> str | None:
    response = requests.post(
        f"{BASE_URL}/login",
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

if __name__ == "__main__":
    session_token = login()
    if session_token is None:
        print("Login failed")
        exit(1)
    else:
        print("Login successful")
    http_answer = me(session_token)
    if http_answer != HTTP_OK:
        print("Me request failed")
        exit(1)
    print("Me request successful")
    http_answer = logout(session_token)
    if http_answer != HTTP_OK:
        print("Logout failed")
        exit(1)
    print("Logout successful")
    should_fail = me(session_token)
    assert should_fail == HTTP_UNAUTHORIZED



