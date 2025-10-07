import itertools
import pandas as pd

def pairwise_overlaps(keyword_to_genes: dict):
    rows = []
    keys = list(keyword_to_genes.keys())
    for a, b in itertools.combinations(keys, 2):
        A, B = keyword_to_genes[a], keyword_to_genes[b]
        inter = sorted(A & B)
        rows.append({
            "keyword_A": a,
            "keyword_B": b,
            "n_A": len(A),
            "n_B": len(B),
            "n_overlap": len(inter),
            "overlap_genes": ",".join(inter)
        })
    return pd.DataFrame(rows)

def common_to_all(keyword_to_genes: dict):
    sets = list(keyword_to_genes.values())
    if not sets:
        return []
    common = set.intersection(*sets) if len(sets) > 1 else sets[0]
    return sorted(common)

def union_all(keyword_to_genes: dict):
    sets = list(keyword_to_genes.values())
    if not sets:
        return []
    return sorted(set.union(*sets))
