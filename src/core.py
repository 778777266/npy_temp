from src.utils import log
from src.config import CONFIG

def run_system():
    log("System starting...")
    log(f"Current mode: {CONFIG['mode']}")
    result = sum(range(5))
    log(f"Computation result: {result}")
    log("System finished.")
