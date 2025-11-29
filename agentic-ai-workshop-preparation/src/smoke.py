from pathlib import Path
from datetime import datetime
import pandas as pd

Path("outputs").mkdir(exist_ok=True)
df = pd.DataFrame([{"TestID": "TC-001", "Title": "Smoke", "Steps": "N/A", "Expected": "OK"}])
out = Path("outputs/test_cases.csv")
df.to_csv(out, index=False)
print("CSV written to:", out.resolve())
print("Time:", datetime.now())
