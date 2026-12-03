
from importlib.metadata import version, PackageNotFoundError

try:
    print("pypdf version:", version("pypdf"))
except PackageNotFoundError:
    print("pypdf is not installed. Run: pip install pypdf")

