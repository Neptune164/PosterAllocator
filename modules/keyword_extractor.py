from keybert import KeyBERT
from collections import Counter
import pandas as pd

# Initialize KeyBERT model
kw_model = KeyBERT()

def extract_keywords(text, top_n=5):
    """
    Extract keywords from a given text using KeyBERT.

    Parameters:
        text (str): The input text (abstract or title).
        top_n (int): The number of top keywords to extract.

    Returns:
        list: A list of extracted keywords.
    """
    if text and text.strip():
        keywords = kw_model.extract_keywords(text, top_n=top_n, stop_words='english')
        return [kw[0] for kw in keywords]
    return []

def process_keywords(data_df, top_n=10):
    """
    Process the input DataFrame to extract keywords for each row
    and consolidate them by 'Judge' or 'Poster #'.

    Parameters:
        data_df (DataFrame): The input DataFrame, which must contain either:
                             - ['Judge', 'Abstract', 'Title'] for judges
                             - ['Poster #', 'Abstract', 'Title'] for posters
        top_n (int): Maximum number of consolidated keywords for each group.

    Returns:
        DataFrame: A DataFrame with either ['Judge', 'Keywords'] or ['Poster #', 'Keywords'].
    """
    # Determine if processing 'Judge' or 'Poster #'
    group_column = 'Judge' if 'Judge' in data_df.columns else 'Poster #'

    # Extract keywords for each row
    data_df['Row Keywords'] = data_df.apply(
        lambda row: extract_keywords(row['Abstract'], top_n=top_n)
        if pd.notna(row['Abstract']) and row['Abstract'].strip() != "No abstract found"
        else extract_keywords(row['Title'], top_n=top_n),
        axis=1
    )

    # Consolidate keywords for each group (Judge or Poster)
    def consolidate_keywords(group):
        all_keywords = [kw for keywords in group['Row Keywords'] for kw in keywords]
        most_common_keywords = Counter(all_keywords).most_common(top_n)
        return [kw for kw, _ in most_common_keywords]

    # Group by 'Judge' or 'Poster #' and consolidate keywords
    consolidated_keywords = data_df.groupby(group_column).apply(consolidate_keywords).reset_index()
    consolidated_keywords.columns = [group_column, 'Keywords']

    return consolidated_keywords

def integrate_keywords_with_dataframe(main_df, keywords_df, id_column):
    """
    Integrate consolidated keywords into the main DataFrame.

    Parameters:
        main_df (DataFrame): The main DataFrame to update.
        keywords_df (DataFrame): The DataFrame containing consolidated keywords.
        id_column (str): The column name used for matching (e.g., 'Judge' or 'Poster #').

    Returns:
        DataFrame: The updated DataFrame with a new 'Keywords' column.
    """
    # Merge keywords into the main DataFrame
    main_df = main_df.merge(keywords_df, on=id_column, how='left')
    main_df['Keywords'] = main_df['Keywords'].apply(
        lambda x: ', '.join(x) if isinstance(x, list) else "No keywords found"
    )
    return main_df