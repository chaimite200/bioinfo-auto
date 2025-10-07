from pathlib import Path
import pandas as pd

CANDIDATE_COLS = [
    "Symbol", "Gene Symbol", "symbol",
    "Gene symbol", "Approved symbol", "Approved Symbol"
]

def load_keyword_lists(folder: str):
    """
    Returns dict: {keyword_name: set_of_gene_symbols}
    Accepts .csv or .xlsx from GeneCards exports.
    Keyword name = file stem (e.g. 'apoptosis.csv' → 'apoptosis')
    """
    folder_p = Path(folder)
    files = sorted([*folder_p.glob("*.csv"), *folder_p.glob("*.xlsx")])
    if not files:
        raise FileNotFoundError(f"No CSV/XLSX files found in {folder_p.resolve()}")

    out = {}
    for fp in files:
        if fp.suffix.lower() == ".csv":
            df = pd.read_csv(fp)
        else:
            df = pd.read_excel(fp)

        gene_col = next((c for c in CANDIDATE_COLS if c in df.columns), None)
        if gene_col is None:
            for c in df.columns:
                if df[c].dtype == "object":
                    gene_col = c
                    break
        if gene_col is None:
            raise ValueError(f"Could not find a gene column in {fp.name}")

        genes = (
            df[gene_col]
            .dropna()
            .astype(str)
            .str.strip()
            .str.upper()
            .drop_duplicates()
        )
        out[fp.stem] = set(genes)
    return out
