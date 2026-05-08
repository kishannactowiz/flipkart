import requests
import urllib3
import time

urllib3.disable_warnings()


session = requests.Session()


headers = {
    'Accept': '*/*',
    'Content-Type': 'application/json',
    'Origin': 'https://www.flipkart.com',
    'Referer': 'https://www.flipkart.com/',
    'User-Agent': (
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
        'AppleWebKit/537.36 (KHTML, like Gecko) '
        'Chrome/147.0.0.0 Safari/537.36'
    ),
    'X-User-Agent': (
        'Mozilla/5.0 FKUA/website/42/website/Desktop'
    ),
}



cookies = {
    'T': 'TI177813568074600183718774959316783367075747530799567721583095306673',
    'vh': '633',
    'vw': '1366',
    'dpr': '1',
    'ud': '2.VogYwlUWqZC3mok_5Tvo2stTYjZu5u2qDbEYJRpeUrEiIztHA4giwD8hAU652G1fRModCoaWXDgXvHElraL3Ew52qTfbEu9Yk5Q1UVtjioP1QzbjLJNScgJ_AD36WgYGVrvvBrKzi6XfaAc4wDq8IA',
    'at': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCIsImtpZCI6ImQ2Yjk5NDViLWZmYTEtNGQ5ZC1iZDQyLTFkN2RmZTU4ZGNmYSJ9.eyJleHAiOjE3Nzk4NjM3MDksImlhdCI6MTc3ODEzNTcwOSwiaXNzIjoia2V2bGFyIiwianRpIjoiOWZjYjhiODctZTdiMS00NzU5LTkwNWItZWRiNWI2ODdhZWVkIiwidHlwZSI6IkFUIiwiZElkIjoiVEkxNzc4MTM1NjgwNzQ2MDAxODM3MTg3NzQ5NTkzMTY3ODMzNjcwNzU3NDc1MzA3OTk1Njc3MjE1ODMwOTUzMDY2NzMiLCJrZXZJZCI6IlZJNzZDREU2MzMzOTBFNDJEMkEzQkQxNDc2NTdGMEQ4QTIiLCJ0SWQiOiJtYXBpIiwidnMiOiJMTyIsInoiOiJIWUQiLCJtIjp0cnVlLCJnZW4iOjN9.lliHv7liqgk5-6MQ40_Gb8cO-D7R7xmDJLRiGxcktog',
    'rt': 'null',
    'K-ACTION': 'null',
    'AMCVS_17EB401053DAF4840A490D4C%40AdobeOrg': '1',
    'AMCV_17EB401053DAF4840A490D4C%40AdobeOrg': '-227196251%7CMCIDTS%7C20581%7CMCMID%7C67135480566511040250802410455185017217%7CMCAID%7CNONE%7CMCOPTOUT-1778142925s%7CNONE%7CMCAAMLH-1778740524%7C12%7CMCAAMB-1778740524%7Cj8Odv6LonN4r3an7LhD3WZrU1bUpAkFkkiY1ncBR96t2PTI',
    '_gcl_au': '1.1.1651589754.1778135748',
    'Network-Type': '4g',
    's_sq': 'flipkart-prd%3D%2526pid%253Dwww.flipkart.com%25253Amens-footwear%25253Ashoe-laces%25253Apr%2526pidt%253D1%2526oid%253DfunctionJr%252528%252529%25257B%25257D%2526oidt%253D2%2526ot%253DLABEL',
    'vd': 'VI76CDE633390E42D2A3BD147657F0D8A2-1778135715917-3.1778148046.1778145373.153589604',
    'S': 'd1t12Pz8/P3hQJz82d0Q/OlgAP1vU11Lw2QmSVQSbMD8Xv5bK9u+LJQhW0Iv9AbRF4nhhw8c4qKi1NM0P4Bu3DG/W2Q==',
    'SN': 'VI76CDE633390E42D2A3BD147657F0D8A2.TOK559BA866561C422CA7F4C8B927F78EA4.1778148046173.LO',
}


session.headers.update(headers)
session.cookies.update(cookies)


def request(api, json_data):

    for attempt in range(3):

        try:

            response = session.post(
                api,
                json=json_data,
                timeout=60,
                verify=False
            )

            print("STATUS :", response.status_code)

            if response.status_code == 200:
                return response.json()

            print(response.text)

            return {}

        except Exception as e:

            print(f"RETRY {attempt+1} :", e)

            time.sleep(10)

    return {}






# import requests


# cookies = {
#     'T': 'YOUR_TOKEN',
#     'vh': '633',
#     'vw': '1366',
# }


# headers = {
#     'Accept': '*/*',
#     'Content-Type': 'application/json',
#     'Origin': 'https://www.flipkart.com',
#     'Referer': 'https://www.flipkart.com/',
#     'User-Agent': 'Mozilla/5.0',
#     'X-User-Agent': 'Mozilla/5.0 FKUA/website/42/website/Desktop',
# }


# def request(api, json_data):

#     response = requests.post(
#         api,
#         cookies=cookies,
#         headers=headers,
#         json=json_data,
#         verify=False,
#         timeout=30

#     )

#     print("STATUS :", response.status_code)

#     if response.status_code == 200:
#         return response.json()

#     print(response.text)

#     return {}