import unittest

import database as db
import client_api as client

USERNAME_TEST: str = "testman"
PASSWORD_TEST: str = "12345"


class CreateDelete(unittest.TestCase):
	def setUp(self):
		r = db.init_db()
		self.assertTrue(r)
		db.reset_db(_ask=False)

	def test_create_and_delete_account(self):
		response: int | None
		response = client.create_account(USERNAME_TEST, PASSWORD_TEST)
		self.assertTrue(response == client.HTTP_OK)
		print("Create account succeeded")

		token = client.login(USERNAME_TEST, PASSWORD_TEST)
		self.assertIsNotNone(token)
		print("Login succeeded")

		response = client.delete_account(username=USERNAME_TEST, token=token)
		self.assertTrue(response == client.HTTP_OK)
		print("Delete account succeeded")

		response = client.me(_token=token)
		self.assertTrue(response == client.HTTP_UNAUTHORIZED)
		print("Token invalid after account deletion")

		response = client.login(USERNAME_TEST, PASSWORD_TEST)
		self.assertTrue(response == client.HTTP_UNAUTHORIZED)


if __name__ == '__main__':
	unittest.main()
