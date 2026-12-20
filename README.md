# Open Library book search

A CLI tool to search books by author and filters them by decade.

## API Used
Open Library Search (https://openlibrary.org/developers/api) - No API key required.

## Setup
1. Create virtual environment 
2. Activate virtual environment 
3. Install requirements for virtual environment 
```
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## How to Run
Use python3 main.py
You will be asked to enter an author (I used "tolkien")
You will be asked to enter a decade to filter (I used "1955") This will only show the books from the range of the decade rounding to 1950 to 1959 
The export prompt will appear only when the chosen decade has a match. If so, you will be asked: Export all cleaned results to CSV? (y/n): (I typed "y").
Each search fetches the first 50 results.

## Example of Run
```
Author to search for: tolkien
Which decade? (example: 1980): 1955
1950 - The Return of the King (J.R.R. Tolkien)
1954 - The Fellowship of the Ring (J.R.R. Tolkien)
1954 - The Lord of the Rings (J.R.R. Tolkien)
1954 - The Two Towers (J.R.R. Tolkien)
Export all cleaned results to CSV? (y/n): y
Saved to books_clean.csv
```
- The screen only shows the 1950s but the CSV holds all cleaned books. Here is a small sample of "books_clean.csv":
```
title,author,author_count,year
The Hobbit,J.R.R. Tolkien,1,1937
The Fellowship of the Ring,J.R.R. Tolkien,1,1954
The Lord of the Rings,J.R.R. Tolkien,1,1954
The Two Towers,J.R.R. Tolkien,1,1954
The Silmarillion,"J.R.R. Tolkien, Christopher Tolkien",2,1977
The Return of the King,J.R.R. Tolkien,1,1950
The Children of Húrin,J.R.R. Tolkien,1,2001
Unfinished Tales of Númenor and Middle-earth,"J.R.R. Tolkien, Christopher Tolkien, ʻImanuʼel Loṭem",3,1980
The Hobbit & The Lord of the Rings [collection/set],J.R.R. Tolkien,1,1979
```

## Extension Track
### Option B - Data Cleaning
- I chose Option B because handling messy data is a core skill for a data analyst. We need to know how to handle missing data or even untrustworthy data. 
- Option B adds a cleaning step for title, author, and year, plus a CSV export of the cleaned data.
- `datetime` is a standard library module (beyond csv). I use it to get the current year, so that years after it become `None`.
- Records are cleaned before filtering, duplicates are removed (the first copy is kept), and years before 1000 or after the current year become `None`.

## Video Demo https://www.loom.com/share/f270c639e7ae4f45a96217fcdf211215 

## Data Cleaning Decisions
**Fields included:** title, author, year, and author_count.

I kept `title`, `author`, and `year` because title and author identify a book, and year is what the decade filter uses. These three come straight from the API. I created `author_count` because the authors are joined into one string, which makes them hard to count. The number is counted from the original author list before it is joined, and a book with no author gets `0`, while the Author column shows `Unknown`. I left out other API fields, such as edition or subject data, because they do not help me search for books by decade.

**Missing or invalid values**
- Title: the whitespace is stripped, if the title is missing or empty it is replaced with `Unknown` so the column stays and no record is lost.
- Author: the whitespace is stripped, if the author is missing or empty it is replaced with `Unknown` so the column stays and no record is lost.
- Year: A missing year `None` stays `None`. Otherwise the value is passed through `int()`, and a value that can't be converted becomes `None`. A year below 1000 or after the current year, which `datetime` provides, also becomes `None`. In the CSV a `None` year appears as an empty cell, and the book is kept so no record is lost.
- Duplicates: A record is a duplicate if the title, author (ignoring capitals and leading/trailing spaces) and year all match. I used this because two entries of The Hobbit have different authors and years, and matching on title alone would have deleted one. 

**Type Coercion**
- year: The API returns the year as an integer, but `clean_year` still runs it through `int()` in case a year ever arrives as text like "1954". If that conversion fails, the year becomes `None`. 

- author_count: The API sends the authors as a list. `author_count` is calculated, not converted: it is the length of the original author list. It tells you how many authors a book has, which the joined string can't. The count is done before the authors are joined into one string. The number a book gets with no author is `0`. The author column shows `Unknown` so someone filtering can tell no authors from one author named Unknown. 