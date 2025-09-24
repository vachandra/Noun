import pytest
from main import extract_nouns

def test_extract_nouns_with_proper_nouns():
    text = "Apple is a company and Tim Cook is the CEO."
    assert extract_nouns(text) == "Apple, Tim, Cook, CEO"

def test_extract_nouns_no_proper_nouns():
    text = "the cat sat on the mat"
    assert extract_nouns(text) == ""

def test_extract_nouns_empty_string():
    text = ""
    assert extract_nouns(text) == ""

def test_extract_nouns_multiple_occurrences():
    text = "John went to Paris and John loved Paris."
    assert extract_nouns(text) == "John, Paris, John, Paris"

def test_extract_nouns_mixed_case():
    text = "john went to PARIS."
    assert extract_nouns(text) == "john, PARIS"

def test_extract_nouns_non_string_input():
    text = 123
    assert extract_nouns(text) == ""
