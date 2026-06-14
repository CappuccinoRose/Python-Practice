from flask import Flask, render_template, request  # 从flask库导入Flask类，render_template函数和request对象
import requests  # 导入requests库，用于发送HTTP请求
from lxml import etree  # 从lxml库导入etree模块，用于解析HTML文档
import random  # 导入random库，用于生成随机数

app = Flask(__name__)  # 创建一个Flask应用实例
url = 'https://pvp.qq.com/web201605/herolist.shtml'  # 定义要爬取的英雄列表页面URL
headers = {  # 定义请求头，模拟浏览器访问
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36 Edg/134.0.0.0'
}

def parse_url(url, headers):  # 定义解析URL的函数
    try:
        response = requests.get(url, headers=headers)  # 发送GET请求
        response.raise_for_status()  # 检查请求是否成功，如果不成功则抛出异常
        response.encoding = 'gbk'  # 设置响应的编码为gbk
        return etree.HTML(response.text)  # 将响应的文本内容转换为HTML元素，并返回
    except requests.RequestException as e:  # 捕获请求过程中的异常
        print(f"请求错误: {e}")  # 打印错误信息
        return None  # 如果发生异常，返回None

def get_details(html):  # 定义获取英雄详细信息的函数
    if html is not None:  # 如果HTML元素不为空
        hero_name = html.xpath('//ul[@class="herolist clearfix"]/li/a/text()')  # 使用XPath获取英雄名字
        hero_image_urls = html.xpath('//ul[@class="herolist clearfix"]/li/a/img/@src')  # 使用XPath获取英雄图片的URL
        return hero_name, hero_image_urls  # 返回英雄名字和图片URL
    else:
        return None  # 如果HTML元素为空，返回None

@app.route('/')  # 定义路由，当访问主页时触发
def home():  # 定义主页的视图函数
    html_content = parse_url(url, headers)  # 调用parse_url函数获取HTML内容
    hero_name, hero_image_url = get_details(html_content)  # 调用get_details函数获取英雄详细信息和图片URL
    return render_template('index.html', hero=zip(hero_name, hero_image_url))  # 渲染index.html模板，并传递英雄信息

if __name__ == '__main__':  # 如果当前脚本作为主程序运行
    app.run(port=1314, debug=True)  # 启动Flask应用，设置端口号为1314，开启调试模式
