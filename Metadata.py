# ----------------------------------
##Python pipeline part 8
#This code fetches SRA metadata
#Hard coded for samples, in future will update pipeline to automate through list of SRAs as input
# ----------------------------------

# %%
#loading libraries
import requests
import pandas as pd
from io import StringIO
# %%

# %%
def get_sra_metadata(srr_list):
    base_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
    print("Retrieving SRA metadata...")
    # Clean accession list
    srr_list = [
        str(x).strip()
        for x in srr_list
        if str(x).strip()
    ]

    # Step 1: Search NCBI for the SRR accessions
    query = " OR ".join(
        f"{acc}[Accession]" for acc in srr_list
    )

    search_params = {
        "db": "sra",
        "term": query,
        "retmode": "json"
    }

    search_response = requests.get(
        base_url + "esearch.fcgi",
        params=search_params,
        timeout=60
    )

    search_response.raise_for_status()

    ids = search_response.json()["esearchresult"]["idlist"]

    if not ids:
        print("No SRA records found.")
        return pd.DataFrame()

    print(f"Found {len(ids)} SRA records.")

    # Step 2: Retrieve metadata in RunInfo CSV format
    fetch_params = {
        "db": "sra",
        "id": ",".join(ids),
        "rettype": "runinfo",
        "retmode": "text"
    }

    fetch_response = requests.get(
        base_url + "efetch.fcgi",
        params=fetch_params,
        timeout=120
    )

    fetch_response.raise_for_status()

    # Step 3: Convert CSV into DataFrame
    metadata = pd.read_csv(
        StringIO(fetch_response.text)
    )

    return metadata
# %%

# %%
#running function
if __name__ == "__main__":

    srr_list = ["SRR40406510", "SRR40406509", "SRR40406518", "SRR40406517"]
    metadata = get_sra_metadata(srr_list)
    print(metadata.head())
    metadata.to_csv("sra_metadata.csv", index = False)
# %%