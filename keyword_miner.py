from Bio import Entrez
from collections import Counter
import re

# Always include your email for NCBI usage
Entrez.email = "johngray13579@gmail.com"

# --- Parameters ---
query = "A549 lung cancer"
num_papers = 100   # increase for deeper mining

print(f"Searching PubMed for: {query}")
handle = Entrez.esearch(db="pubmed", term=query, retmax=num_papers)
record = Entrez.read(handle)
ids = record["IdList"]
print(f"Found {len(ids)} papers")

# --- Fetch abstracts ---
if not ids:
    raise SystemExit("No papers found.")

handle = Entrez.efetch(db="pubmed", id=",".join(ids),
                       rettype="abstract", retmode="text")
abstracts = handle.read().lower()

# --- Tokenize and clean ---
words = re.findall(r"[a-zA-Z\-]+", abstracts)
common = [w for w in words if len(w) > 5]  # skip short words

# --- Filter obvious non-biological stopwords ---
skip = {
    "cancer", "cells", "study", "using", "human", "expression",
    "genes", "analysis", "results", "these", "showed", "model",
    "conclusion", "demonstrated", "significant", "effect"
}
filtered = [w for w in common if w not in skip]

# --- Count and rank ---
counts = Counter(filtered)
print("\nTop 30 biological terms in A549 literature:\n")
for term, n in counts.most_common(30):
    print(f"{term:<20} {n}")

