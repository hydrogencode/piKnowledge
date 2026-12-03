title: pip install fails
keywords: pip hatası, pip install error, wheel build failed, externally managed, pip sorunu
1. externally-managed-environment: use apt python3-NAME or a venv.
2. Build errors: install build tools and -dev packages (build-essential, python3-dev, libffi-dev).
3. Prefer prebuilt wheels: piwheels is configured on Raspberry Pi OS.
4. Check the Python version the package supports.
Pitfalls: breaking system Python with --break-system-packages.
