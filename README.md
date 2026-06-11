# Poster Allocator v1.2

## Overview
Poster Allocator is a Python-based system that assigns posters to judges in research showcase events. Using keyword extraction and a greedy algorithm, it provides an efficient and optimal match between judges and posters based on their areas of expertise.

## Key Features
- Use Semantic Scholar API to fetch abstracts for judges based on their names.
- Extracts keywords from judges' abstracts and posters using KeyBERT.
- Matches judges and posters using a combination of TF-IDF and cosine similarity.
- Employs a greedy algorithm to assign posters to judges, ensuring balanced workloads and time availability.

## Requirements
- **Language**: 100% Python
- **Dependencies**:
  - [KeyBERT](https://github.com/MaartenGr/KeyBERT)
  - [scikit-learn](https://scikit-learn.org/)
  - [pandas](https://pandas.pydata.org/)
- Install all dependencies with:
  ```bash
  pip install -r requirements.txt
  ```

## How to Run

### 1. Prepare Input Files
- Place the input Excel files (`judge list` and `poster list`) in the `data` folder.
  - Example file names:
    - `data/judges.xlsx` (for the judge list)
    - `data/posters.xlsx` (for the poster list)

### 2. Execute the Program
- Open a terminal and run the following command:
    ```bash
    python main.py -j data/judges.xlsx -p data/posters.xlsx
    ```
  - Replace `judges.xlsx` and `posters.xlsx` with the actual file names if they are different.

### 3. Check Output Files
- After execution, output files will be saved in the `output` folder. 
  - Example output files:
    - `output/updated_judges.xlsx`: Updated judge list with assigned posters.
    - `output/updated_posters.xlsx`: Updated poster list with assigned judges.
    - `output/poster_summary.xlsx`: Summary indicating whether each poster has been assigned.

---

### **Explanation of Parameters**
| Parameter | Description                              |
|-----------|------------------------------------------|
| `-j`      | Path to the judge list Excel file.       |
| `-p`      | Path to the poster list Excel file.      |

---

### **Example Run**
If your input files are named `example_judges.xlsx` and `example_posters.xlsx`, run:
  ```bash
  python main.py -j data/example_judges.xlsx -p data/example_posters.xlsx
  ```

## Input and Output
### Input
- **Judge List**: An Excel file containing the following columns:
  - `Judge`: Unique ID for each judge.
  - `Judge FirstName`: First name of the judge.
  - `Judge LastName`: Last name of the judge.
  - `Department`: Judge's department.
  - `Hour available`: Time availability (e.g., `1`, `2`, or `both`).

- **Poster List**: An Excel file containing the following columns:
  - `Poster #`: Unique ID for each poster.
  - `Title`: Title of the poster.
  - `Abstract`: Abstract of the poster.
  - `Advisor FirstName`: First name of the advisor.
  - `Advisor LastName`: Last name of the advisor.

### Output
1. **Updated Judge List**: Adds a column specifying the posters assigned to each judge.
2. **Updated Poster List**: Adds two columns specifying the judges assigned to each poster.
3. **Assignment Status**: A new Excel file indicating whether each poster has been assigned judges.

## Modules
1. **`data_loader.py`**: Loads and cleans input data.
2. **`keyword_extractor.py`**: Extracts keywords from abstracts and titles.
3. **`professor_info_fetch.py`**: Fetches academic information and keywords for judges using the Semantic Scholar API.
4. **`poster_allocator.py`**: Matches posters and judges using a greedy algorithm.

## Future Directions
- **Keyword Library**: Store judges' keywords in a separate database to avoid repeated API requests for recurring names.
- **Enhanced Matching**: Integrate more advanced NLP models like BERT for improved keyword extraction and semantic understanding.

## Updates

### v1.2
  - Removed the Keywords column from the output files for judges and posters.
  - Added full names (Judge FirstName + Judge LastName) to the poster output, ensuring better clarity in results.

### v1.1
- **Added command-line arguments**:
  - Use `-j` to specify the judge list file and `-p` for the poster list file.
  - No need to manually modify `main.py`.
- **Updated README** to include command-line usage instructions.

### v1.0
- Initial release with poster assignment using:
  - **TF-IDF** and **cosine similarity** for keyword relevance.
  - A **greedy algorithm** to match judges and posters.
- Outputs three Excel files:
  1. Updated judge list with assigned posters.
  2. Updated poster list with assigned judges.
  3. Summary of assignment status.

## Contributors
- **Wanruo Chen**: Lead Developer
- **Zhao Wang**: Contributor
- **Hao Li**: Contributor