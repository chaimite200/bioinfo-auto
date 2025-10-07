from Bio import Entrez, Medline
from collections import Counter
import re

Entrez.email = "your_email@example.com"  # put your email
QUERY = 'A549[Title/Abstract] AND (lung OR pulmonary) AND (human[MeSH Terms] OR Homo sapiens[Organism])'
RETMAX = 200

ids = Entrez.read(Entrez.esearch(db="pubmed", term=QUERY, retmax=RETMAX))["IdList"]
recs = list(Medline.parse(Entrez.efetch(db="pubmed", id=",".join(ids), rettype="medline", retmode="text")))

terms=[]
for r in recs:
    for t in r.get("MH", []):
        terms.append(re.sub(r"\s*/.*$", "", t).strip())

bad={"Humans","Mice","Rats","Animals","Cell Line","Cell Line, Tumor",
     "Adenocarcinoma","Lung Neoplasms","Carcinoma, Non-Small-Cell Lung"}
cnt=Counter([t for t in terms if t and t not in bad])

print("\nTop MeSH terms:\n")
for t,n in cnt.most_common(30):
    print(f"{t:<40} {n}")

with open("outputs/keywords_from_mesh.txt","w") as f:
    for t,_ in cnt.most_common(50):
        f.write(t+"\n")

print("\nSaved to outputs/keywords_from_mesh.txt")
