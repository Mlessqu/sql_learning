import database as db
import client_api as client
import test_fixture

USERNAME_TEST: str = "testman"
PASSWORD_TEST: str = "12345"


class CreateDeleteTest(test_fixture.TestFixture):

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
