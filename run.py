from src.load_genecards import load_keyword_lists
from src.overlaps import pairwise_overlaps, common_to_all
from src.write_outputs import (
    write_pairwise, write_common,
    write_metascape_input, write_counts_table
)
from src.highlight_excel import make_highlight_pair_excel

DATA_DIR = "data/genecards_exports"
OUT_DIR = "outputs"

def main():
    # 1) Load lists exported from GeneCards
    kw = load_keyword_lists(DATA_DIR)

    # 2) Pairwise overlaps & counts (Excel-duplicate equivalent)
    df_pairs = pairwise_overlaps(kw)
    pair_csv = write_pairwise(df_pairs, OUT_DIR)
    counts_csv = write_counts_table(kw, OUT_DIR)

    # 3) Common to all keywords
    common = common_to_all(kw)
    common_csv = write_common(common, OUT_DIR, "common_genes_all.csv")

    # 4) Metascape input
    metascape_txt = write_metascape_input(common, OUT_DIR)

    # 5) Optional highlight Excel for first two lists
    if len(kw) >= 2:
        keys = list(kw.keys())
        make_highlight_pair_excel(
            sorted(kw[keys[0]]), sorted(kw[keys[1]]),
            out_path=f"{OUT_DIR}/highlight_pair.xlsx",
            name_a=keys[0], name_b=keys[1]
        )

    print("Done.")
    print(f"- Pairwise overlaps: {pair_csv}")
    print(f"- Keyword counts:    {counts_csv}")
    print(f"- Common (ALL):      {common_csv}  (n={len(common)})")
    print(f"- Metascape input:   {metascape_txt}")
    if len(kw) >= 2:
        print(f"- Highlight Excel:   {OUT_DIR}/highlight_pair.xlsx")

if __name__ == "__main__":
    main()
