from Bio import Entrez

Entrez.email = "santeri.tani@live.com"

def fetch_papers(search_term, max_results=50):
    search_handle = Entrez.esearch(db="pubmed", term=search_term, retmax=max_results)
    search_results = Entrez.read(search_handle)
    search_handle.close()

    pmids = search_results["IdList"]

    fetch_handle = Entrez.efetch(db="pubmed", id=pmids, rettype="medline", retmode="xml")
    papers = Entrez.read(fetch_handle)
    fetch_handle.close()

    corpus = []
    for article in papers["PubmedArticle"]:
        article_data = article["MedlineCitation"]["Article"]
        title = article_data["ArticleTitle"]
        if "Abstract" not in article_data:
            continue
        abstract_parts = article_data["Abstract"]["AbstractText"]
        abstract = " ".join(str(part) for part in abstract_parts)
        corpus.append({"title": str(title), "abstract": abstract})

    return corpus