import requests
import datetime

def fetch_books(author, limit=20):
    try:
        response = requests.get(
            "https://openlibrary.org/search.json",
            params={"author": author, "limit": limit},
            timeout=10,
        )
        response.raise_for_status()
        return response.json()["docs"]
    except requests.exceptions.RequestException as e:
        print("Could not get books:", e)
        return[]

def parse_books(docs):
    books = []
    for doc in docs:
        books.append({
            "title": doc.get("title", "Unknown"),
            "author": ", ".join(doc.get("author_name", ["Unknown"])),
            "year": doc.get("first_publish_year"),
        })
    return books

def filter_by_decade (books, decade):
    matches = []
    for book in books:
        if book["year"] is not None and (book["year"] // 10) * 10 == decade :
            matches.append(book)
    return sorted(matches, key=lambda book: book["year"])

def display_books(books):
    if not books:
        print("No matches found")
        return
    for book in books:
        print(f"{book['year']} - {book['title']} ({book['author']})")

def clean_text(value):
    if value is None:
        return "Unknown"
    value = value.strip()
    if not value:
        return "Unknown"
    return value

def clean_year(value):
    if value is None:
        return None
    try:
        year = int(value)
    except (ValueError, TypeError):
        return None
    current_year = datetime.date.today().year
    if year < 1000 or year > current_year:
        return None
    return year

def main():
    author = input("Author to search for: ")
    if not author:
        print("Please enter an author.")
        return
    
    books = parse_books(fetch_books(author))

    decade_input = input("Which decade? (example: 1980): ")
    try:
        decade = int(decade_input)
        decade = (decade // 10)*10
    except ValueError:
        print("Please enter a year like 1980.")
        return
    display_books(filter_by_decade(books,decade))

main()
