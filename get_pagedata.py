import requests


cookies = {
    'T': 'YOUR_TOKEN',
    'vh': '633',
    'vw': '1366',
}


headers = {
    'Accept': '*/*',
    'Content-Type': 'application/json',
    'Origin': 'https://www.flipkart.com',
    'Referer': 'https://www.flipkart.com/',
    'User-Agent': 'Mozilla/5.0',
    'X-User-Agent': 'Mozilla/5.0 FKUA/website/42/website/Desktop',
}


def request(api, json_data):

    response = requests.post(
        api,
        cookies=cookies,
        headers=headers,
        json=json_data
    )

    print("STATUS :", response.status_code)

    if response.status_code == 200:
        return response.json()

    print(response.text)

    return {}