import os
import time
from datetime import datetime

while True:
    print(
        f"{datetime.utcnow()} "
        f"Worker running. "
        f"Version={os.getenv('VERSION', 'unknown')}",
        flush=True
    )
    time.sleep(30)