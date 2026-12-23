from bs4 import BeautifulSoup

with open("demo.html", encoding='utf-8') as f:
    html_doc = f.read()

soup = BeautifulSoup(html_doc, 'html.parser')

links = soup.find_all("a")
for link in links:
    print(link.name, link["href"], link.get_text())
