import requests
from markitdown import MarkItDown
from bs4 import BeautifulSoup

__version__ = "0.0.1"

md = MarkItDown()

GB2RS_NEWS_SCRIPT_PAGE_URL = (
    "https://rsgb.org/main/blog/category/news/gb2rs/gb2rs-news-scripts/"
)


def gb2rs_docx_url_to_markdown(input_url):
    """
    Takes in a URL pointing at a GB2RS News Script docx
    file, retrieves it then converts it to a markdown string
    """
    ## retrieve docx
    result = requests.get(input_url)
    ## convert to markdown
    md_res = md.convert(result).text_content

    return md_res


def get_latest_gb2rs_script_pages():
    """
    Retrieves a list of URLs from the GB2RS News Scripts page
    corresponding to landing pages for the latest 6 editions
    of the GB2RS News Script.
    """
    news_page = BeautifulSoup(
        requests.get(GB2RS_NEWS_SCRIPT_PAGE_URL).text, "html.parser"
    )

    post_title_elm_list = news_page.findAll("h2", attrs={"class": "post-title"})

    post_title_urls = [x.find("a", href=True)["href"] for x in post_title_elm_list]

    return post_title_urls


def get_gb2rs_docx_url_from_script_page(input_script_page_url):
    """
    Takes in a GB2RS News Script landing page URL, and finds
    the link to the actual docx file on the page
    """
    script_page = BeautifulSoup(requests.get(input_script_page_url).text, "html.parser")

    docx_url = [
        x["href"]
        for x in script_page.findAll("a", href=True)
        if x["href"].endswith(".docx")
    ]

    if len(docx_url):
        return docx_url[0]
    else:
        raise Exception(f"No docx URLs found on page {input_script_page_url}")

def main():
    latest_news_script_page_url = get_latest_gb2rs_script_pages()[0]
    latest_news_script_docx_url = get_gb2rs_docx_url_from_script_page(
        latest_news_script_page_url
    )
    latest_news_script_markdown = gb2rs_docx_url_to_markdown(
        latest_news_script_docx_url
    )

    print(latest_news_script_markdown)

if __name__ == "__main__":
    main()