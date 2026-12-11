# fresh new db for each test suite
import auth_service
import database as db
import subprocess
import unittest


class Fixture:
	def __init__(self) -> None:
		self.db_initialized = False
		self.auth_service: None | subprocess.Popen[bytes] = None

	def init_fixture(self):
		if not self.db_initialized:
			print("Initializing database...")
			if db.init_db():
				self.db_initialized = True
			else:
				assert False, "Database initialization failed."
		if self.auth_service is None:
			print("Initializing auth service...")
			self.auth_service = auth_service.run_service()

	def reset_fixture(self):
		db.reset_db(_ask=False)


	def stop_fixture(self) -> bool:
		auth_service.stop_service(self.auth_service)
		self.auth_service = None
		if db.stop_db():
			self.db_initialized = False
			return True
		return False

class TestFixture(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.fixture = Fixture()
		cls.fixture.init_fixture()
	@classmethod
	def tearDownClass(cls):
		cls.fixture.stop_fixture()
	def setUp(self):
		self.fixture.reset_fixture()

if __name__ == '__main__':
	"-m unittest discover -b -v"