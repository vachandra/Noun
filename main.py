import pandas as pd
import spacy

# Load English NLP model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading language model for the first time. This may take a few minutes.")
    from spacy.cli import download
    download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def extract_nouns(text):
    """
    Extracts proper nouns from a given text.
    """
    if not isinstance(text, str):
        return ""
    doc = nlp(text)
    nouns = [token.text for token in doc if token.pos_ == "PROPN"]  # Proper Nouns
    return ", ".join(nouns)

def process_excel(input_file, output_file):
    """
    Reads an Excel file, extracts nouns from a 'Sentence' column,
    and saves the result to a new Excel file.
    """
    df = pd.read_excel(input_file)
    df['Nouns'] = df['Sentence'].apply(extract_nouns)
    df.to_excel(output_file, index=False)
    print(f"Processing complete. Output saved to {output_file}")

if __name__ == "__main__":
    # This part of the script will only run when executed directly
    # In a real application, you would pass the file path as an argument
    # For demonstration, we'll create a dummy dataframe

    # Create a dummy DataFrame for demonstration
    data = {'Sentence': ['Apple is looking at buying U.K. startup for $1 billion',
                         'San Francisco considers banning sidewalk delivery robots',
                         'London is a big city in the United Kingdom.']}
    df_dummy = pd.DataFrame(data)

    # Create a dummy excel file
    dummy_input_filename = "dummy_input.xlsx"
    df_dummy.to_excel(dummy_input_filename, index=False)

    # Process the dummy file
    process_excel(dummy_input_filename, "noun_extraction_result.xlsx")
