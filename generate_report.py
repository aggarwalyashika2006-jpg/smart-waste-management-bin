import pandas as pd

from reportlab.platypus import *
from reportlab.lib.styles import getSampleStyleSheet

df = pd.read_csv("data/bin_log.csv")

total_readings = len(df)

avg_fill = round(df["Fill"].mean(), 2)

max_fill = round(df["Fill"].max(), 2)

min_fill = round(df["Fill"].min(), 2)

full_bins = len(
    df[df["Status"] == "FULL"]
)

alerts = len(
    df[df["Alert"] == "YES"]
)

pdf = SimpleDocTemplate(
    "reports/Waste_Report.pdf"
)

styles = getSampleStyleSheet()

elements = []

elements.append(
    Paragraph(
        "Smart Waste Management & Bin Level Detection System",
        styles["Title"]
    )
)

elements.append(Spacer(1,20))

elements.append(
    Paragraph(
        f"Total Readings: {total_readings}",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"Average Fill Percentage: {avg_fill}%",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"Maximum Fill Percentage: {max_fill}%",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"Minimum Fill Percentage: {min_fill}%",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"Full Bin Events: {full_bins}",
        styles["BodyText"]
    )
)

elements.append(
    Paragraph(
        f"Alerts Generated: {alerts}",
        styles["BodyText"]
    )
)

pdf.build(elements)

print("Professional Report Generated")