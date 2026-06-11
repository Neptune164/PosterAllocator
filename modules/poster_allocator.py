from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

def prepare_data(judge_df, posters_df):
    """
    Preprocess data to prepare for TF-IDF vectorization.
    """
    judge_keyword = judge_df['Keywords'].fillna(" ").apply(lambda x: " ".join(x))
    posters_keyword = posters_df['Keywords'].fillna(" ").apply(lambda x: " ".join(x))
    return judge_keyword, posters_keyword

def vectorize_keywords(judge_keywords, posters_keywords):
    """
    Vectorize keywords usig TF-IDF
    """
    tfidf = TfidfVectorizer()
    combined_keywords = pd.concat([judge_keywords, posters_keywords], axis=0)
    tfidf_matrix = tfidf.fit_transform(combined_keywords)
    return tfidf_matrix[:len(judge_keywords)], tfidf_matrix[len(judge_keywords):]

def compute_similarity(judge_tfidf, posters_tfidf):
    """"
    Compute cosine similarity between judges and posters.
    """
    return cosine_similarity(judge_tfidf, posters_tfidf)

def greedy_assignment(similarity_matrix, judges_df, posters_df):
    """
    Greedy assignment of posters to judges based on similarity scores.

    Parameters:
        similarity_matrix (ndarray): Similarity scores between judges and posters.
        judges_df (DataFrame): DataFrame of judges.
        posters_df (DataFrame): DataFrame of posters.

    Returns:
        DataFrame, DataFrame: Updated judges_df and posters_df.
    """
    # Add columns to track assignments
    judges_df['Assigned Posters'] = [[] for _ in range(len(judges_df))]
    posters_df['Judge 1'] = None
    posters_df['Judge 2'] = None

    # Iterate over each poster
    for poster_idx, poster in posters_df.iterrows():
        # Get similarity scores for the current poster
        scores = similarity_matrix[:, poster_idx]

        # Replace 'both' with 0 for comparison purposes
        judges_df['Hour available'] = judges_df['Hour available'].replace('both', 0)

        # Find eligible judges
        eligible_judges = judges_df[
            ((judges_df['Hour available'] == poster['Poster #'] % 2 + 1) | (judges_df['Hour available'] == 0)) &
            (judges_df['Assigned Posters'].str.len() < 6)
        ].copy()

        # Sort eligible judges by similarity score
        eligible_judges['Similarity'] = scores[eligible_judges.index]
        eligible_judges = eligible_judges.sort_values(by='Similarity', ascending=False)

        # Assign the top 2 judges to this poster
        selected_judges = eligible_judges.head(2)
        if len(selected_judges) >= 2:
            full_name_1 = f"{selected_judges.iloc[0]['Judge FirstName']} {selected_judges.iloc[0]['Judge LastName']}"
            full_name_2 = f"{selected_judges.iloc[1]['Judge FirstName']} {selected_judges.iloc[1]['Judge LastName']}"
            posters_df.at[poster_idx, 'Judge 1'] = full_name_1
            posters_df.at[poster_idx, 'Judge 2'] = full_name_2

            # Update the judges' Assigned Posters
            for judge_idx in selected_judges.index:
                judges_df.at[judge_idx, 'Assigned Posters'].append(poster['Poster #'])

    return judges_df, posters_df