import json
from request import request


def pagedata(api, search):

    json_data = {
        'pageUri': f'/search?q={search}&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off',
        'pageContext': {
            'fetchSeoData': True,
            'paginatedFetch': False,
            'pageNumber': 1,
        },
        'requestContext': {
            'type': 'BROWSE_PAGE',
            'ssid': 'jrxia7f6wg0000001778138185517',
            'sqid': '0ye6hzg6280000001778138200497',
        },
    }

    data = request(api, json_data)

    # SAVE COMPLETE RESPONSE
    with open('response.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    return data


pagedata(
    'https://2.rome.api.flipkart.com/api/4/page/fetch',
    'shoes for men'
)