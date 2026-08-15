import streamlit as st
import requests
import json

st.title("Research Paper Search Tool")

query = st.text_input("Enter a research topic:")
year_filter = st.text_input("Filter by year (optional):")

if st.button("Search"):
    search_query = query
    if year_filter:
        search_query += f" AND PUB_YEAR:{year_filter}"

    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
    params = {"query": search_query, "format": "json", "pageSize": 10}

    response = requests.get(url, params=params)
    data = response.json()
    results = data["resultList"]["result"]

    if not results:
        st.write("No papers found.")
    else:
        for paper in results:
            title = paper.get("title", "No title available")
            authors = paper.get("authorString", "Authors not listed")
            abstract = paper.get("abstractText", "No abstract available")
            pmid = paper.get("pmid")
            year = paper.get("pubYear", "Unknown year")

            st.subheader(f"{title} ({year})")
            st.write(f"**Authors:** {authors}")
            st.write(f"**Abstract:** {abstract[:300]}...")
            if pmid:
                st.write(f"[Read paper](https://europepmc.org/article/MED/{pmid})")
            st.markdown("---")