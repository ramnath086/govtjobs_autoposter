import requests
from bs4 import BeautifulSoup
from datetime import datetime

def scrape_ssc():
    url = "https://ssc.nic.in/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    jobs = []
    # Example: adjust selector based on SSC website structure
    for item in soup.select(".notice-board li")[:5]:
        title = item.get_text(strip=True)
        link = item.find("a")["href"]
        jobs.append({
            "title": title,
            "link": link,
            "date": datetime.today().strftime("%d-%m-%Y"),
            "snippet": title[:100] + "..."
        })
    return jobs

def scrape_upsc():
    url = "https://upsc.gov.in/examinations"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    jobs = []
    for item in soup.select(".view-content li")[:5]:
        title = item.get_text(strip=True)
        link = item.find("a")["href"]
        jobs.append({
            "title": title,
            "link": link,
            "date": datetime.today().strftime("%d-%m-%Y"),
            "snippet": title[:100] + "..."
        })
    return jobs

def scrape_jobs():
    # Aggregate jobs from multiple sites
    jobs = []
    jobs.extend(scrape_ssc())
    jobs.extend(scrape_upsc())
    # Can add Employment News, NCS, Kerala PSC similarly
    return jobs
