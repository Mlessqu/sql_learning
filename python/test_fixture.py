# fresh new db for each test suite
import auth_service
import database as db
import auth_service as service
import subprocess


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
			self.auth_service = service.run_service()

	def reset_fixture(self):
		db.reset_db(_ask=False)


	def stop_fixture(self) -> bool:
		if db.stop_db():
			self.db_initialized = False
			service.stop_service(self.auth_service)
			self.auth_service = None
			return True
		return False


