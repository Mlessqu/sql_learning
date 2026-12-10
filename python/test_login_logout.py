import client_api
from python import client_api

if __name__ == "__main__":
    session_token = client_api.login()
    if session_token is None:
        print("Login failed")
        exit(1)
    else:
        print("Login successful")
    http_answer = client_api.me(session_token)
    if http_answer != client_api.HTTP_OK:
        print("Me request failed")
        exit(1)
    print("Me request successful")
    http_answer = client_api.logout(session_token)
    if http_answer != client_api.HTTP_OK:
        print("Logout failed")
        exit(1)
    print("Logout successful")
    should_fail = client_api.me(session_token)
    assert should_fail == client_api.HTTP_UNAUTHORIZED



