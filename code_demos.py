"""
EXECUTE
EXECUTE notepad.exe

"""

import subprocess
#original
subprocess.call(r'C:\Windows\System32\notepad.exe')

# old
# Capture the exit status
status = subprocess.call(["ls", "-l"])

if status == 0:
    print("Command executed successfully!")
else:
    print(f"Command failed with exit code: {status}")

# modern
try:
    subprocess.run(["ls", "-l"], check=True)
    print("Success!")
except subprocess.CalledProcessError as e:
    print(f"Failed with code {e.returncode}")

# logging examples
import logging

# Configure the logger to record "CRITICAL" events and higher
logging.basicConfig(
    filename='server_app.log',
    level=logging.CRITICAL,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)


def stop_server():
    # Your logic to gracefully close server connections goes here

    # Record the app/server down event
    logging.critical("The Application/Server has been shut down.")


if __name__ == "__main__":
    stop_server()
    print("Server down record added to server_app.log.")

import logging

# Setting level to INFO tells Python to capture INFO, WARNING, ERROR, and CRITICAL
logging.basicConfig(
    filename='server_activity.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# 1. Log a regular uptime note (INFO level)
logging.info("SERVER STATUS: Online and operating normally.")

# 2. Log a severe down event (CRITICAL level)
logging.critical("SERVER STATUS: Down / Unable to connect to the network.")

import logging
import sys

# Configure logger to save to a file with detailed timestamps
logging.basicConfig(
    filename='server_status.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)


def log_server_start():
    """Call this when the server starts up."""
    logging.info("SERVER STATUS: Online / Started successfully.")


def log_server_heartbeat():
    """Call this periodically (e.g., every 5 minutes) to log routine uptime."""
    logging.info("SERVER STATUS: Healthy / Regular uptime check.")


def log_server_clean_shutdown():
    """Call this when you manually or safely stop the server."""
    logging.info("SERVER STATUS: Offline / Graceful shutdown initiated.")


def log_server_crash(error_message):
    """Call this in an exception block if the server fails unexpectedly."""
    logging.critical(f"SERVER STATUS: Down / Unexpected failure: {error_message}")


# Example Usage
if __name__ == "__main__":
    try:
        log_server_start()

        # Simulate a regular uptime check note
        log_server_heartbeat()

        # Simulate an unexpected error/crash scenario
        raise ConnectionError("Database connection lost.")

    except Exception as e:
        log_server_crash(str(e))
        sys.exit(1)

