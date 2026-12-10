import pathlib
import subprocess
#envs
DB_URI = "postgresql://postgres:mleko1235@localhost:5432/auth_service"
ROOT = pathlib.Path(__file__).resolve().parent.parent

RESET_COMMAND = ["psql", DB_URI, "-f", f"{ROOT}/sql/reset_database.sql"]
INIT_COMMAND = ["psql", DB_URI, "-f", f"{ROOT}/sql/init.sql"]
STOP_COMMAND = ["psql", DB_URI, "-f", f"{ROOT}/sql/stop.sql"]

def init_db() -> bool:
    output = subprocess.run(INIT_COMMAND, capture_output=True, text=True)
    if output.returncode == 0:
        print("Database initialized.")
        return True
    print("Failed to init database.")
    print(output.stderr)
    return False

def reset_db(_ask : bool = True) -> bool:
    choice : str
    while _ask:
        print("Resetting database, all data will be lost. Are you sure? y/n")
        choice = input().strip().lower()
        if choice == "y":
            break
        elif choice == "n":
            print("Failed to reset database. User declined.")
            return False

    output = subprocess.run(RESET_COMMAND, capture_output=True, text = True)
    if output.returncode == 0:
        print("Database reset successful.")
        return True
    else:
        print("Failed to reset database.")
        print(output.stderr)
        return False


def stop_db() -> bool:
    print("WARNING: EMPTY STUB FUNC")
    print("Failed to stop db.")
    return False


