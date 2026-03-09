import requests
import xml.etree.ElementTree as ET
import csv

def search_arxiv(query, max_results=5, category=None, author=None):
    """
    Search arXiv for papers matching the query, with optional category and author filters.
    """
    search_query = f"all:{query}"
    
    if category:
        search_query = f"cat:{category}+AND+{search_query}"
    if author:
        search_query = f"au:{author}+AND+{search_query}"

    url = f"http://export.arxiv.org/api/query?search_query={search_query}&start=0&max_results={max_results}"
    response = requests.get(url)
    if response.status_code != 200:
        print("Error fetching data:", response.status_code)
        return []

    root = ET.fromstring(response.text)
    papers = []

    for entry in root.findall('{http://www.w3.org/2005/Atom}entry'):
        title = entry.find('{http://www.w3.org/2005/Atom}title').text
        authors = [a.find('{http://www.w3.org/2005/Atom}name').text 
                   for a in entry.findall('{http://www.w3.org/2005/Atom}author')]
        summary = entry.find('{http://www.w3.org/2005/Atom}summary').text
        link = entry.find('{http://www.w3.org/2005/Atom}id').text
        
        papers.append({
            'title': title.strip(),
            'authors': authors,
            'summary': summary.strip(),
            'link': link
        })
    
    return papers

def save_to_csv(papers, filename="papers.csv"):
    """
    Save a list of paper dictionaries to a CSV file.
    """
    if not papers:
        print("No papers to save.")
        return
    
    keys = ['title', 'authors', 'summary', 'link']
    
    with open(filename, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for paper in papers:
            # Join authors list into a single string
            paper_row = paper.copy()
            paper_row['authors'] = ", ".join(paper_row['authors'])
            writer.writerow(paper_row)
    
    print(f"Saved {len(papers)} papers to {filename}")

if __name__ == "__main__":
    query = input("Enter a keyword to search papers: ")
    category = input("Enter category code (or leave blank): ").strip() or None
    author = input("Enter author name (or leave blank): ").strip() or None
    max_results = int(input("Enter max number of results to fetch: "))

    results = search_arxiv(query, max_results=max_results, category=category, author=author)
    
    if not results:
        print("No papers found.")
    else:
        # Print all fetched papers
        for i, paper in enumerate(results, 1):
            print(f"\nPaper {i}: {paper['title']}")
            print("Authors:", ", ".join(paper['authors']))
            print("Link:", paper['link'])
            print("Summary:", paper['summary'][:200] + "...\n")  # first 200 chars

        # Ask to save **once**
        save_option = input("Do you want to save the results to CSV? (y/n): ").strip().lower()
        if save_option == 'y':
            save_to_csv(results)