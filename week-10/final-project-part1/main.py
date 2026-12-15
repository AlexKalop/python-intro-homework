import requests
import datetime
import csv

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
            "author_count": len(doc.get("author_name", [])),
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

def clean_books(books):
    cleaned = []
    seen = set()
    for book in books:
        title = clean_text(book["title"])
        author = clean_text(book["author"])
        year = clean_year(book["year"])

        key = (title.lower(), author.lower(), year)
        if key in seen:
            continue
        seen.add(key)

        cleaned.append({
            "title": title,
            "author": author,
            "author_count": book["author_count"],
            "year": year,
        })
    return cleaned

def export_to_csv(books, filename="books_clean.csv"):
    fieldnames = ["title", "author", "author_count", "year"]
    with open(filename,"w", newline="", encoding= "utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(books)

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
# test = [
#     {"title": "The Hobbit", "author": "J.R.R. Tolkien", "author_count": 1, "year": 1937},
#     {"title": " the hobbit ", "author": "j.r.r. tolkien", "author_count": 1, "year": "1937"},
#     {"title": "", "author": "Someone", "author_count": 1, "year": 3000},
# ]
# cleaned = clean_books(test)
# for book in cleaned:
#     print(book)
# export_to_csv(cleaned)