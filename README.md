# Machine Learning Noun Extractor

This project contains a Python script that uses machine learning, specifically Natural Language Processing (NLP) with the `spaCy` library, to extract proper nouns from sentences. The script is designed to be run in a Google Colab environment. It takes an Excel file containing sentences as input, processes them to identify proper nouns, and outputs a new Excel file with the extracted nouns.

## Prerequisites

Before running the script, you need to have the following libraries installed. The script will attempt to install these for you.

*   `spacy`: A popular library for Natural Language Processing in Python.
*   `openpyxl`: A library to read/write Excel 2010 xlsx/xlsm/xltx/xltm files.
*   `en_core_web_sm`: The small English language model for `spaCy`.

## Usage

1.  **Open in Google Colab**: Upload and open the `machine_learning_noun.py` file in a Google Colab notebook.
2.  **Run the Script**: Run all the cells in the notebook.
3.  **Upload Your File**: When prompted, upload your Excel file. The file should have a column named `Sentence`.
4.  **Download the Result**: The script will automatically process the file and provide a download link for the output file, `noun_extraction_result.xlsx`.

## Input and Output

### Input

The input must be an Excel file (`.xlsx`) with a column named `Sentence`. Each row in this column should contain the text you want to process.

Example `input.xlsx`:

| Sentence                            |
| ----------------------------------- |
| John went to Paris last summer.     |
| Apple is looking at buying a U.K. startup for $1 billion. |

### Output

The output is an Excel file named `noun_extraction_result.xlsx`. It will contain all the original columns from your input file, plus a new column named `Nouns` that contains the extracted proper nouns from each sentence, separated by commas.

Example `noun_extraction_result.xlsx`:

| Sentence                            | Nouns         |
| ----------------------------------- |---------------|
| John went to Paris last summer.     | John, Paris   |
| Apple is looking at buying a U.K. startup for $1 billion. | Apple, U.K.   |

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.
