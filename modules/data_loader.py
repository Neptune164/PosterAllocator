import pandas as pd

def load_excel(file_path):
    """
    Load an Excel file into a pandas DataFrame.
    :param file_path: Path to the Excel file.
    :return: pandas DataFrame.
    """
    try:
        data = pd.read_excel(file_path)
        print(f"Successfully loaded file: {file_path}")
        return data
    except Exception as e:
        print(f"Error loading file: {file_path}, {e}")
        return None

def clean_data(df):
    """
    Perform basic cleaning on the DataFrame.
    :param df: pandas DataFrame to clean.
    :param required_column: columns list to clean.
    :return: Cleaned DataFrame.
    """
    original_count = len(df)
    missing_count = df.isnull().any(axis=1).sum()
    if missing_count > 0:
        print(f"Total rows with missing values: {missing_count}")
    else:
        print("No missing values detected.")
    # Drop rows with missing values in critical columns
    df = df.dropna(how="any")
    
    print(f"Original rows: {original_count}, Cleaned rows: {len(df)}")
    return df

def save_result(judge_df, posters_df, output_dir):
    judge_df = judge_df.drop(['Keywords', 'Unnamed: 0'], axis=1)
    posters_df = posters_df.drop('Row Keywords', axis=1)
    judge_df.to_excel(f"{output_dir}/updated_judges.xlsx", index=False)
    posters_df.to_excel(f"{output_dir}/updated_posters.xlsx", index=False)

     # Create a new table for poster status
    poster_status = pd.DataFrame({
        'Poster Title': posters_df['Title'],
        'Status': posters_df[['Judge 1', 'Judge 2']].notnull().all(axis=1).astype(int)
    })
    poster_status.to_excel(f"{output_dir}/poster_status.xlsx", index=False)