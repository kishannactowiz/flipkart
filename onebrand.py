from request import request
import json


def get_filtered_products(api, search, filter_param):

    pageUri = (
        f"/search?q={search}"
        f"&p[]={filter_param}"
        f"&otracker=search"
    )

    json_data = {
        'pageUri': pageUri,

        'pageContext': {
            'fetchSeoData': True,
            'paginatedFetch': False,
            'pageNumber': 1,
        },

        'requestContext': {
            'type': 'BROWSE_PAGE',
        },
    }

    data = request(api, json_data)


    with open("filters.json", "r", encoding="utf-8") as f:
        filters = json.load(f)

    with open('filtered.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)

    return data


get_filtered_products(
    'https://2.rome.api.flipkart.com/api/4/page/fetch',
    'shoes',
    'facets.brand[]=PUMA'
)