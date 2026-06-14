import requests
from lxml import etree

def parse_url(url, headers):
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # 如果请求返回了失败的状态码，将抛出HTTPError异常
        response.encoding = 'utf-8'
        return etree.HTML(response.text)
    except requests.RequestException as e:
        print(f"请求错误: {e}")
        return None

def get_details(article_html):
    if article_html is not None:
        article_title = article_html.xpath('//div[@class="reader-main"]/h1[@class="title"]/text()')[0]
        article_list = article_html.xpath("//div[@id='content']/p/text()")
        article_content = '\n'.join(article_list)  # 使用join来拼接字符串,不需要for循环拼接
        return {
                'article_title': article_title,
                'article_content': article_content,
            }
    else:
        return None

def save_details(article):
    with open(article['article_title']+'.txt', 'w', encoding='utf-8') as f:
       f.write(f"{article['article_title']}\n\n{article['article_content']}\n\n")

def main():
    base_url = 'https://www.22biqu.com/biqu6730/6582392.html'
    headers = {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36 Edg/134.0.0.0'
    }
    article = get_details(parse_url(base_url,headers))
    save_details(article)


if __name__ == '__main__':
    main()
