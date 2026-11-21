"""Configuration loaded from environment variables."""
import os

UNRAID_URL = os.getenv("UNRAID_URL", "").rstrip("/")
UNRAID_API_KEY = os.getenv("UNRAID_API_KEY", "")
TIDBYT_DEVICE_ID = os.getenv("TIDBYT_DEVICE_ID", "")
TIDBYT_API_KEY = os.getenv("TIDBYT_API_KEY", "")
# Push target. Default is the Tidbyt cloud; point this at a Tronbyt server to
# stay local, e.g. http://192.168.1.77:8010/v0
TIDBYT_API_BASE = os.getenv("TIDBYT_API_BASE", "https://api.tidbyt.com/v0").rstrip("/")
_update_interval_raw = os.getenv("UPDATE_INTERVAL", "3600")
try:
    UPDATE_INTERVAL = int(_update_interval_raw)
except ValueError:
    raise ValueError(f"UPDATE_INTERVAL must be an integer, got: {_update_interval_raw!r}")
METRICS = [m.strip().lower() for m in os.getenv("METRICS", "cpu,ram,array,uptime").split(",")]
if len(METRICS) > 4:
    import warnings
    warnings.warn(f"METRICS limited to 4 items for grid layout; ignoring {METRICS[4:]}")
    METRICS = METRICS[:4]
TEMP_UNIT = os.getenv("TEMP_UNIT", "F").upper()

# Validate
if not UNRAID_URL:
    raise ValueError("UNRAID_URL environment variable is required")
if not UNRAID_API_KEY:
    raise ValueError("UNRAID_API_KEY environment variable is required")
if not TIDBYT_DEVICE_ID:
    raise ValueError("TIDBYT_DEVICE_ID environment variable is required")
if not TIDBYT_API_KEY:
    raise ValueError("TIDBYT_API_KEY environment variable is required")
