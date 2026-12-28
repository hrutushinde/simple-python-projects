import pytest
from contact_book import ContactBook

@pytest.fixture
def book():
    return ContactBook()

def test_add_contact(book):
    book.add_contact("Hrutu" , "1234567890")

    assert book.contacts["Hrutu"] == "1234567890"

def test_view_contacts(book):
    book.add_contact("Hrutu" , "1234567890")
    book.add_contact("Sudhanshu" , "9876543210")

    assert book.view_contacts() == {
        "Hrutu" : "1234567890",
        "Sudhanshu" : "9876543210"
    }

def test_search_contact(book):
    book.add_contact("Hrutu" , "1234567890")

    assert book.search_contact("Hrutu") == "1234567890"

def test_search_missing_contact(book):
    assert book.search_contact("Unknown") is None

def test_delete_contact(book):
    book.add_contact("Hrutu" , "1234567890")

    assert book.delete_contact("Hrutu") is True 
    assert "Hrutu" not in book.contacts

def test_add_empty_contact(book):
    with pytest.raises(ValueError):
        book.add_contact("", "9876543210")

def test_duplicate_contact(book):
    book.add_contact("Rahul", "9876543210")

    with pytest.raises(ValueError):
        book.add_contact("Rahul", "9999999999")

def test_delete_missing_contact(book):
    with pytest.raises(KeyError):
        book.delete_contact("Unknown")
