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
# def filter_by_decade (books, start_year):
#     decade = input("What decade to filter?")
#     decade_filter = []
#     for book in books:
#         if decade.lower()==book["start_year"].lower():
#             decade_filter.append(book)
#     if not decade_filter:
#         print("No matches found")
#         return
#     decade_filter=sorted(decade_filter, key=lambda book:book["start_year"]reverse=True)
#     print (decade_filter)

books = parse_books(fetch_books("tolkien"))
for book in books:
    print(book)