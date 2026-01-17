import bibtexparser
from operator import itemgetter
import os

# Specify the directory to list (e.g., current directory '.')
directory_path = '.' 

# Get a list of all files and directories within the specified path
contents = os.listdir(directory_path)

# Print each item in the list
for item in contents:
    print(item)

INPUT = "./publications.bib"   # Save your BibTeX content in this file
OUTPUT = "publications.md"

# Load BibTeX file
with open(INPUT, encoding="utf-8") as f:
    bib = bibtexparser.load(f)

# Extract entries with year as integer
entries = []
for e in bib.entries:
    year = e.get("year", "0")
    try:
        year_int = int(year)
    except ValueError:
        year_int = 0
    entries.append({
        "title": e.get("title", "No title"),
        "authors": e.get("author", ""),
        "venue": e.get("journal", e.get("booktitle", "")),
        "year": year_int,
        "url": e.get("url", "")
    })

# Sort most recent first
entries = sorted(entries, key=itemgetter("year"), reverse=True)

# Write Markdown
lines = ["# Publications\n"]
for e in entries:
    emoji = "📄"
    line = f"- {emoji} **{e['title']}**, {e['authors']}, {e['venue']}, {e['year']}"
    if e['url']:
        line += f". [Link]({e['url']})"
    lines.append(line)

with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Wrote {len(entries)} publications to {OUTPUT}")
