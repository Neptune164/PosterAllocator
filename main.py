from modules.data_loader import load_excel, clean_data, save_result
from modules.keyword_extractor import process_keywords, integrate_keywords_with_dataframe
from modules.professor_info_fetch import process_professors_with_keywords
from modules.poster_allocator import vectorize_keywords, compute_similarity, greedy_assignment
import pandas as pd
import os
import argparse

# Load and clean input data
# abstracts_file = "data/Sample_input_abstracts.xlsx"
# judges_file = "data/test_judge.csv"

parse = argparse.ArgumentParser()
parse.add_argument("-j", "--judges", type=str, required=True, help="Path to input judge list")
parse.add_argument("-p", "--posters", type=str, required=True, help="Path to input posters")
parse.add_argument("-r", "--ranking", type=str, help="Path to input posters with scores")
# Parse arguments
args = parse.parse_args()

# Replace hardcoded file paths with parsed arguments
abstracts_file = args.posters
judges_file = args.judges

# Ensure the provided files exists
if not os.path.exists(abstracts_file):
    raise FileNotFindError(f"Poster File not found: {abstracts_file}")
if not os.path.exists(judges_file):
    raise FileNotFindError(f"Poster File not found: {judges_file}")

abstracts_df = load_excel(abstracts_file)
# judges_df = load_excel(judges_file)
judges_df = pd.read_csv(judges_file)
"""
TESTING
"""

abstracts_df = clean_data(abstracts_df)
judges_df = clean_data(judges_df)

# judges_df = process_professors_with_keywords(judges_df)

poster_kw_df = process_keywords(abstracts_df, top_n=10)
posters = integrate_keywords_with_dataframe(abstracts_df, poster_kw_df, id_column='Poster #')

judge_tfidf, posters_tfidf = vectorize_keywords(judges_df['Keywords'], posters['Keywords'])

similarity_matrix = compute_similarity(judge_tfidf, posters_tfidf)
update_jud_df, update_pos_df = greedy_assignment(similarity_matrix, judges_df, abstracts_df)

output_dir = "./output"
save_result(update_jud_df,update_pos_df,output_dir)