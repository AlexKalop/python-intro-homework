import requests

def fetch_books(author):
    try:
        response = requests.get(
            "https://openlibrary.org/search.json",
            params={"author": author, "limit": 20},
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

books = parse_books(fetch_books("tolkien"))
for book in books:
    print(book)