import feedparser
from datetime import datetime, timedelta
import re

# --- Configs ---
search_query = '(ti:RLVR OR abs:RLVR OR (ti:"reinforcement learning" AND ti:"verifiable reward") OR (abs:"reinforcement learning" AND abs:"verifiable reward"))'
days_back = 30
max_results = 50
section_marker = "### 🔄 Auto-Fetched Recent Papers"


# --- Get Papers ---
from urllib.parse import urlencode, quote

def fetch_arxiv_results():
    base_url = "https://export.arxiv.org/api/query?"

    search_query = '(ti:RLVR OR abs:RLVR OR (ti:"reinforcement learning" AND ti:"verifiable reward") OR (abs:"reinforcement learning" AND abs:"verifiable reward"))'

    params = {
        "search_query": search_query,
        "sortBy": "lastUpdatedDate",
        "sortOrder": "descending",
        "max_results": 50,
    }
    url = base_url + urlencode(params, quote_via=quote)

    feed = feedparser.parse(url)
    return feed.entries


def filter_recent(entries):
    cutoff_date = datetime.utcnow() - timedelta(days=days_back)
    return [e for e in entries if datetime.strptime(e.updated, "%Y-%m-%dT%H:%M:%SZ") > cutoff_date]


# --- Format Markdown Entries ---
arxiv_id_pattern = re.compile(r"arxiv\.org/(?:abs|pdf)/([^\s)\]]+?)(?:v\d+)?(?:\.pdf)?(?=[\s)\]]|$)")


def format_paper(entry):
    title = entry.title.strip().replace('\n', ' ')
    authors = ', '.join(a.name for a in entry.authors)
    date = entry.updated.split("T")[0]
    match = arxiv_id_pattern.search(entry.link)
    link = f"https://arxiv.org/abs/{match.group(1)}" if match else entry.link
    return f"- **{title}** <{date}>  \n  *{authors}*. [[Paper]]({link})"


# --- Skip papers the README already lists ---
def arxiv_ids(text):
    return set(arxiv_id_pattern.findall(text))


def filter_new(entries, listed_ids):
    new_papers = []
    seen = set(listed_ids)
    for e in entries:
        ids = arxiv_ids(e.link)
        if ids & seen:
            continue
        seen |= ids
        new_papers.append(e)
    return new_papers


# --- Inject into README ---
def update_readme(new_papers):
    with open("README.md", "r", encoding="utf-8") as f:
        lines = f.readlines()

    try:
        idx = lines.index(f"{section_marker}\n")
    except ValueError:
        idx = len(lines)
        lines.append(f"\n{section_marker}\n")

    new_papers = filter_new(new_papers, arxiv_ids("".join(lines)))

    # Insert papers
    papers_md = [format_paper(p) + "\n" for p in new_papers]
    updated_lines = lines[:idx + 1] + papers_md + lines[idx + 1:]

    with open("README.md", "w", encoding="utf-8") as f:
        f.writelines(updated_lines)

    return new_papers


# --- Run ---
if __name__ == "__main__":
    entries = fetch_arxiv_results()
    recent = filter_recent(entries)
    inserted = update_readme(recent)
    print(f"Inserted {len(inserted)} recent papers ({len(recent) - len(inserted)} already listed).")
