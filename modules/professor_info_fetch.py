from modules.keyword_extractor import process_keywords, integrate_keywords_with_dataframe
import requests
import pandas as pd
import time

# API Base URLs
AUTHOR_SEARCH_URL = "https://api.semanticscholar.org/graph/v1/author/search"
AUTHOR_PAPERS_URL = "https://api.semanticscholar.org/graph/v1/author/{author_id}/papers"

def fetch_professor_info(row):
    """
        Fetch author id according to the name of jugdes
    """
    name = f"{row['Judge FirstName']} {row['Judge LastName']}"
    params = {
        "query": name,
        "fields": "authorId,name,paperCount"
    }
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"}
    response = requests.get(AUTHOR_SEARCH_URL, params=params, headers=headers)
    
    if response.status_code == 200:
        try:
            data = response.json()
            if "data" in data and len(data["data"]) > 0:
                return data["data"][0]  # Return the first matched author data
        except Exception as e:
            print(f"Error parsing JSON for {name}: {e}")
            print(f"Response text: {response.text}")
    else:
        print(f"API request failed for {name} with status code {response.status_code}")
        print(f"Response text: {response.text}")
    time.sleep(2)
    return None

def get_papers_by_author(author_id):
    """
        Get information of papers
    """
    url = AUTHOR_PAPERS_URL.format(author_id=author_id)
    params = {"fields": "title,abstract,paperId"}
    headers = {"User-Agent": "Python API Client"}
    response = requests.get(url, params=params, headers=headers)
    
    if response.status_code == 200:
        return response.json().get("data", [])
    return []

def process_professors_with_keywords(professors_df, top_n=10):
    """
    Process professors and their associated papers to extract and integrate keywords.

    Parameters:
        professors_df (DataFrame): DataFrame containing professor information.
                                   Must have columns ['Judge', 'Judge FirstName', 'Judge LastName', 'Department', 'Hour available'].
        top_n (int): Maximum number of consolidated keywords for each professor.

    Returns:
        DataFrame: Updated professors DataFrame with an added 'Keywords' column.
    """
    all_papers = []

    for _, row in professors_df.iterrows():
        author_data = fetch_professor_info(row)
        
        if author_data and "authorId" in author_data:
            author_id = author_data["authorId"]
            papers = get_papers_by_author(author_id)

            for paper in papers:
                all_papers.append({
                    "Judge": row["Judge"],  # Associate professor name
                    "Title": paper.get("title", "No title found"),
                    "Abstract": paper.get("abstract", "No abstract found")
                })

    # Convert to DataFrame
    papers_df = pd.DataFrame(all_papers)

    if papers_df.empty:
        print("Warning: No papers found for any professors.")

    # Extract keywords and consolidate them for each professor
    professor_keywords_df = process_keywords(papers_df, top_n=top_n)

    # Integrate keywords into the professors DataFrame
    updated_professors_df = integrate_keywords_with_dataframe(professors_df, professor_keywords_df, id_column='Judge')

    return updated_professors_df