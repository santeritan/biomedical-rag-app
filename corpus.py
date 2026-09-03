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
        medline = article["MedlineCitation"]
        article_data = medline["Article"]

        title = article_data["ArticleTitle"]

        if "Abstract" not in article_data:
            continue
        abstract_parts = article_data["Abstract"]["AbstractText"]
        abstract = " ".join(str(part) for part in abstract_parts)

        # PMID — the PubMed ID, for building the reference link
        pmid = str(medline["PMID"])

        # Authors — format as "Smith et al." (first author's last name)
        authors = "Unknown"
        if "AuthorList" in article_data and len(article_data["AuthorList"]) > 0:
            first_author = article_data["AuthorList"][0]
            if "LastName" in first_author:
                authors = first_author["LastName"]
                if len(article_data["AuthorList"]) > 1:
                    authors += " et al."

        corpus.append({
            "title": str(title),
            "abstract": abstract,
            "pmid": pmid,
            "authors": authors
        })

    return corpus