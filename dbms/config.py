import os
from dotenv import load_dotenv
import oracledb
import sys

# Load environment variables from a .env file
load_dotenv()

# --- Connection Parameters ---
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_DSN = os.getenv("DB_DSN")  # e.g., 'localhost:1521/XE'

# Check if required environment variables are set
if not all([DB_USER, DB_PASSWORD, DB_DSN]):
    print("FATAL ERROR: Database credentials (DB_USER, DB_PASSWORD, DB_DSN) must be set in the .env file.")
    sys.exit(1)

# --- THICK MODE INITIALIZATION FOR ORACLE 11g XE ---
try:
    oracledb.init_oracle_client(
        lib_dir=r"C:\Users\SWATI\Downloads\instantclient-basic-windows.x64-23.26.0.0.0\instantclient_23_0"
    )
    print("Oracle Client Thick Mode Initialized.")
except Exception as e:
    print("FATAL ERROR: Could not initialize Oracle Client Thick mode.")
    print(f"Details: {e}")
    sys.exit(1)


def get_connection():
    """Establishes and returns an Oracle database connection using oracledb."""
    try:
        conn = oracledb.connect(
            user=DB_USER,
            password=DB_PASSWORD,
            dsn=DB_DSN
        )
        print("Connected as:", DB_USER)
        return conn
    except oracledb.Error as e:
        error, = e.args
        print(f"Database connection error: {error.message}")
        raise
    except Exception as e:
        print(f"An unexpected error occurred during connection: {e}")
        raise
