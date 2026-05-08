from request import request
import json



def all_filters(api,search):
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
    data = request(api,json_data)

    slots = data.get('RESPONSE',{}).get('slots',[])


    filters = {}
    keys = []
    price_combination = []
    for s in slots:
        if s.get('widget', {}).get('type') == 'FILTERS':
            facets = s.get('widget', {}).get('data', {}).get('filters', {}).get('facetResponse', {}).get('facets', [])
            

            for f in facets:
                if f.get('id') == 'price_range':
                    for p in f.get('values'):
                        for c in p.get('values'):
                            keys.append(c.get('key'))

                            ranges = [(keys[i], keys[i+1]) for i in range(len(keys)-1)]
                        for r in ranges:
                            price_combination.append(f'facets.price_range.from={r[0]},facets.price_range.to={r[-1]}')
                    filters['price'] = price_combination
                title = f.get('title')
                if title:
                    values = [
                        v.get('resource', {}).get('params')
                        for group in f.get('values', [])
                        for v in group.get('values', [])
                    ]

                    filters[title] = values

    with open('filters.json','w',encoding='utf-8') as f:
        json.dump(filters,f,indent=4,ensure_ascii=False)

    return filters

all_filters('https://2.rome.api.flipkart.com/api/4/page/fetch','shoes for men')