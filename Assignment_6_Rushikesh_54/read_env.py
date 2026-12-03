"""Load the database location for the data project."""
from pathlib import Path
import os
from dotenv import load_dotenv
import matplotlib
import numpy
import pandas

load_dotenv(Path(__file__).with_name(".env"))
print("Database URL:", os.environ["DATABASE_URL"])
print("pandas", pandas.__version__, "| numpy", numpy.__version__, "| matplotlib", matplotlib.__version__)
