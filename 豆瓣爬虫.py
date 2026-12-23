import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. 下载所有HTML页面
def get_htmls():
    """
    下载所有的HTML页面，将html作为元素组成list返回
    :return: list(r.text)
    """
    htmls = []
    page_indexs = range(0, 250, 25)
    for idx in page_indexs:
        url = f"https://movie.douban.com/top250?start={idx}&filter="
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                                 'AppleWebKit/537.36 (KHTML, like Gecko) '
                                 'Chrome/79.0.3945.130 Safari/537.36 OPR/66.0.3515.115'}
        try:
            r = requests.get(url, headers=headers)
            r.raise_for_status()
            r.encoding = r.apparent_encoding
            htmls.append(r.text)
        except:
            htmls.append("产生异常，请检查")
    return htmls

# 2. 解析单个HTML
def parse_single_html(html):
    """解析单个HTML，得到数据"""
    soup = BeautifulSoup(html, 'html.parser')
    article_items = soup.find_all("div", class_="item")
    datas = []
    for article_item in article_items:
        rank = article_item.find("em").get_text()
        info = article_item.find("div", class_="info")
        title = info.find("span", class_="title").get_text()
        stars = info.find("div", class_="bd").find("div").find_all("span")
        rating_star = stars[0]["class"][0].replace("rating", "").replace("-t", "")
        rating_num = stars[1].get_text()
        comments = stars[3].get_text()
        datas.append({
            "rank": rank,
            "title": title,
            "rating_star": rating_star,
            "rating_num": rating_num,
            "comments": comments.replace("人评价", "")
        })
    return datas

# 3. 主程序 + pandas导出excel
if __name__ == "__main__":
    htmls = get_htmls()
    all_datas = []
    for html in htmls:
        all_datas.extend(parse_single_html(html))
    print(f"共爬取{len(all_datas)}条数据")
    df = pd.DataFrame(all_datas)
    df.to_excel("豆瓣电影TOP250.xlsx", index=False)