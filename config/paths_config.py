import os

# Define base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Define paths for data
TRAIN_PATH = os.path.join(BASE_DIR, "artifacts", "raw", "data.csv")
TEST_PATH = os.path.join(BASE_DIR, "artifacts", "raw", "data.csv") # Placeholder as discussed
