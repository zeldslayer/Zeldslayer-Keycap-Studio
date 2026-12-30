"""Print the current environment; does not install or change anything."""
import importlib.metadata as metadata
import platform
import sys
import shapely

if __name__ == "__main__":
    print(sys.version)
    print("Platform:", platform.platform(), platform.machine())
    print("GEOS:", shapely.geos_version_string)
    for package in ("shapely", "numpy", "defusedxml", "pytest", "iniconfig", "packaging", "pluggy", "pygments", "colorama"):
        try:
            print(f"{package}: {metadata.version(package)}")
        except metadata.PackageNotFoundError:
            print(f"{package}: not installed")
