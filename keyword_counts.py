from Bio import Entrez
Entrez.email = "Johngray13579@gmail.com"

keywords = [
    "apoptosis",
    "oxidative stress",
    "drug resistance",
    "autophagy",
    "cell proliferation",
    "signal transduction",
    "reactive oxygen species",
    "antineoplastic agents"
]

print(f"{'Keyword':<30} PubMed papers mentioning 'A549 + keyword'")
print("-"*70)

for kw in keywords:
    term = f"A549 {kw}"
    handle = Entrez.esearch(db="pubmed", term=term, retmax=0)
    count = Entrez.read(handle)["Count"]
    print(f"{kw:<30} {count}")
