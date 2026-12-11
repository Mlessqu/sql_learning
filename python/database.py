import pathlib
import subprocess
import tempfile

##ENVS
ROOT = pathlib.Path(__file__).resolve().parent.parent
PG_DATA_DIR = ROOT / "sql" / "data"
PG_USER = "postgres"
PG_ADDRESS = "localhost"
PG_PORT = "5433"
PG_DB = "auth_service"
PG_PASSWORD = "mleko1235"
DB_URI = f"postgresql://{PG_USER}:{PG_PASSWORD}@{PG_ADDRESS}:{PG_PORT}/{PG_DB}"

##Cli commands to create and manage local postgres db
INIT_CLUSTER_COMMAND = ["initdb", "-D", str(PG_DATA_DIR), "-U", PG_USER, "-A", "scram-sha-256"]
STATUS_CLUSTER_COMMAND = ["pg_ctl", "-D", str(PG_DATA_DIR), "status"]
START_CLUSTER_COMMAND = ["pg_ctl", "-D", str(PG_DATA_DIR), "-l", str(PG_DATA_DIR / "logfile"), "-o",
                         f"-p {PG_PORT} -k {PG_DATA_DIR} -h {PG_ADDRESS}", "start"]
STOP_DB_COMMAND = ["pg_ctl", "-D", str(PG_DATA_DIR), "stop"]

##SQL querries commands
CHECK_IF_DB_EXISTS_QUERY = ["psql", f"postgresql://{PG_USER}:{PG_PASSWORD}@{PG_ADDRESS}:{PG_PORT}/postgres", "-tA",
                              "-f", f"{ROOT}/sql/check_db.sql"]
CREATE_DB_QUERY = ["psql", f"postgresql://{PG_USER}:{PG_PASSWORD}@{PG_ADDRESS}:{PG_PORT}/postgres", "-f",
                     f"{ROOT}/sql/create_db.sql"]
INITIALIZE_DB_SCHEMA_QUERY = ["psql", DB_URI, "-f", f"{ROOT}/sql/init.sql"]
RESET_CLEAN_DB_QUERY = ["psql", DB_URI, "-f", f"{ROOT}/sql/reset_database.sql"]


def _ensure_db_folder_cluster_initialized() -> bool:
	if not (PG_DATA_DIR / "PG_VERSION").exists():
		print("No database cluster folder detected...")
		# VOODO magic to bypass passing password in args, we create temporary file and write password into it,
		# i hate this stupid shit, why??? ;_; QwQ
		with tempfile.NamedTemporaryFile(mode="w") as pass_file:
			pass_file.write(PG_PASSWORD)
			pass_file.flush()
			init_result = subprocess.run(INIT_CLUSTER_COMMAND + [f"--pwfile={pass_file.name}"],
			                             capture_output=True,
			                             text=True)
			if init_result.returncode != 0:
				print("Failed to init database cluster folder.")
				print(init_result.stderr)
				return False
			print("Initializing database cluster folder...")
	return True


def _ensure_db_server_cluster_running() -> bool:
	db_status = subprocess.run(args=STATUS_CLUSTER_COMMAND,
	                           capture_output=True, text=True)
	if db_status.returncode == 0:
		print("PostgreSQL server is already running.")
	if db_status.returncode != 0:
		start_result = subprocess.run(args=START_CLUSTER_COMMAND,
		                              capture_output=True, text=True)
		if start_result.returncode != 0:
			print("Failed to start PostgreSQL server.")
			print(start_result.stderr)
			return False
		print("Starting PostgreSQL server...")
	return True
def _ensure_db_created_on_server() -> bool:
	db_created_status = subprocess.run(args=CHECK_IF_DB_EXISTS_QUERY,
	                                        capture_output=True, text=True)
	if db_created_status.returncode != 0:
		print("Connection error...")
		print(db_created_status.stderr)
		return False
	if db_created_status.stdout.strip() != "1":
		print(f"Creating {PG_DB} database...")
		create_db_result = subprocess.run(args=CREATE_DB_QUERY,
		                                  capture_output=True, text=True)
		if create_db_result.returncode != 0:
			print(f"Failed to create {PG_DB} database.")
			print(create_db_result.stderr)
			return False
	return True
def _apply_schema() -> bool:
	status = subprocess.run(args=INITIALIZE_DB_SCHEMA_QUERY, capture_output=True, text=True)
	if status.returncode != 0:
		print("Failed to initialize database schema.")
		print(status.stderr)
		return False
	print("Initializing database schema...")
	return True

def init_db() -> bool:
	if not _ensure_db_folder_cluster_initialized():
		return False
	if not _ensure_db_server_cluster_running():
		return False
	if not _ensure_db_created_on_server():
		return False
	if not _apply_schema():
		return False
	return True



def reset_db(_ask: bool = True) -> bool:
	choice: str
	while _ask:
		print("Resetting database, all data will be lost. Are you sure? y/n")
		choice = input().strip().lower()
		if choice == "y":
			break
		elif choice == "n":
			print("Failed to reset database. User declined.")
			return False

	output = subprocess.run(args = RESET_CLEAN_DB_QUERY,
	                        capture_output=True,
	                        text=True)
	if output.returncode == 0:
		print("Database reset successful.")
		return True
	else:
		print("Failed to reset database.")
		print(output.stderr)
		return False


def stop_db() -> bool:
	output = subprocess.run(args = STOP_DB_COMMAND,
	                        capture_output=True,
	                        text=True)
	if output.returncode != 0:
		print("Failed to stop database.")
		print(output.stderr)
		return False
	print("Stopping database...")
	return True
