import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUTH_SERVICE = ROOT / "cmake-build-debug" / "auth_service"


def run_service() -> subprocess.Popen[bytes]:
	handle = subprocess.Popen(args=[AUTH_SERVICE], cwd=ROOT)
	return handle

def stop_service(subprocess: subprocess.Popen[bytes]) -> None:
	subprocess.terminate()
	subprocess.wait()