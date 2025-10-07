from pathlib import Path
import pandas as pd

def ensure_outdir(path="outputs"):
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p

def write_pairwise(df, outdir="outputs"):
    p = ensure_outdir(outdir)
    path = p / "pairwise_overlaps.csv"
    df.to_csv(path, index=False)
    return str(path)

def write_common(common_genes, outdir="outputs", fname="common_genes_all.csv"):
    p = ensure_outdir(outdir)
    pd.DataFrame({"gene": common_genes}).to_csv(p / fname, index=False)
    return str(p / fname)

def write_metascape_input(genes, outdir="outputs"):
    p = ensure_outdir(outdir)
    path = p / "metascape_input.txt"
    with open(path, "w", encoding="utf-8") as f:
        for g in genes:
            f.write(f"{g}\n")
    return str(path)

def write_counts_table(keyword_to_genes, outdir="outputs"):
    p = ensure_outdir(outdir)
    rows = [{"keyword": k, "n_genes": len(v)} for k, v in keyword_to_genes.items()]
    df = pd.DataFrame(rows).sort_values("keyword")
    path = p / "keyword_counts.csv"
    df.to_csv(path, index=False)
    return str(path)
