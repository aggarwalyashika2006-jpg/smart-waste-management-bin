import random
import pandas as pd
from datetime import datetime
import time
import os

# -----------------------------
# Configuration
# -----------------------------
BIN_HEIGHT = 50  # cm

DATA_FOLDER = "data"
CSV_FILE = os.path.join(DATA_FOLDER, "bin_log.csv")

# Create data folder if not exists
os.makedirs(DATA_FOLDER, exist_ok=True)

# -----------------------------
# Functions
# -----------------------------
def calculate_fill_percentage(distance):
    fill = ((BIN_HEIGHT - distance) / BIN_HEIGHT) * 100

    if fill < 0:
        fill = 0

    if fill > 100:
        fill = 100

    return round(fill, 2)


def get_bin_status(fill_percentage):
    if fill_percentage < 40:
        return "EMPTY"
    elif fill_percentage < 80:
        return "HALF FULL"
    else:
        return "FULL"


def get_alert(fill_percentage):
    if fill_percentage >= 80:
        return "YES"
    return "NO"


# -----------------------------
# Create CSV Header if Missing
# -----------------------------
if not os.path.exists(CSV_FILE):

    df = pd.DataFrame(columns=[
        "Timestamp",
        "Distance",
        "Fill",
        "Status",
        "Alert"
    ])

    df.to_csv(CSV_FILE, index=False)

# -----------------------------
# Main Loop
# -----------------------------
print("=" * 50)
print("SMART WASTE MANAGEMENT SYSTEM STARTED")
print("=" * 50)

while True:

    # Simulated distance reading
    distance = round(random.uniform(2, 50), 2)

    fill_percentage = calculate_fill_percentage(distance)

    status = get_bin_status(fill_percentage)

    alert = get_alert(fill_percentage)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n")
    print("=" * 50)
    print("Timestamp :", timestamp)
    print("Distance  :", distance, "cm")
    print("Fill %    :", fill_percentage)
    print("Status    :", status)
    print("Alert     :", alert)

    row = pd.DataFrame({
        "Timestamp": [timestamp],
        "Distance": [distance],
        "Fill": [fill_percentage],
        "Status": [status],
        "Alert": [alert]
    })

    row.to_csv(
        CSV_FILE,
        mode="a",
        header=False,
        index=False
    )

    time.sleep(5)