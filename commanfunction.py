import json
from lxml import html
import requests
import gzip
import hashlib
import re
import random

def writeJson(data,filename):
    with open(f"{filename}.json","w",encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False)

def writePy(data,filename):
    with open(f"{filename}.py","a",encoding="utf-8") as f:
        f.write(data)


def readJson(filename):
    with open(f"{filename}.json","r",encoding="utf-8") as f:
        data = f.read()
    return data

def extractJsonDataFromHtml(data,tag,attribute,value):
    root = html.fromstring(data)
    jsondata = root.xpath(f'string(//{tag}[contains(@{attribute},"{value}")])')
    return json.loads(jsondata)

def getPageDataWithAnyMethod(method,url,params=None,cookies=None,headers=None,json_data=None):
    response = requests.request(method,url, params=params,cookies=cookies,headers=headers,json=json_data)
    if response.status_code == 200:
        return response.text
    else:
        print(response.status_code)

def read_txt_data(filename):
    with open(filename,"r") as f:
        data = f.read()
    return data

def write_html_direct_gzip(html_data, gz_file="output.html.gz"):
    with gzip.open(gz_file, "wt", encoding="utf-8") as f:
        f.write(html_data)
    return gz_file

def read_html_direct_gzip(gz_file="output.html.gz"):
    with gzip.open(gz_file, "rt", encoding="utf-8") as f:
        return f.read()

def encode_data(data):
    encodedata = data.encode()
    hash_url = hashlib.sha256(encodedata)
    hex_dig = hash_url.hexdigest()
    filename = hex_dig + ".html.gz"   
    return filename

def getUserAgent():
    list_of_userAgent = (read_txt_data("chrome.txt")).split("\n")
    return random.choice(list_of_userAgent)