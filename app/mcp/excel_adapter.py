import pandas as pd

class ExcelAdapter:
    def load(self, path: str) -> list[dict]:
        df = pd.read_excel(path)
        df.columns = [c.lower() for c in df.columns]
        return df.to_dict(orient="records")
