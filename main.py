from request import request
import json
import time
import mysql.connector



# MYSQL CONNECTION
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="actowiz",
    database="flipkart_db"
)

cursor = db.cursor()


# CREATE TABLE

cursor.execute("""
CREATE TABLE IF NOT EXISTS shoes_products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_name TEXT,
    product_link TEXT
)
""")


# LOAD FILTERS

with open("filters.json", "r", encoding="utf-8") as f:
    filters = json.load(f)

brands = filters.get("Brand", [])


# LOOP BRANDS
for brand in brands:

    pageUri = (
        f"/search?q=shoes"
        f"&p%5B%5D={brand}"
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

    print(f"\nFETCHING : {brand}")

    data = request(
        'https://2.rome.api.flipkart.com/api/4/page/fetch',
        json_data
    )

    try:

        schemas = data["RESPONSE"]["pageData"]["seoData"]["schema"]

        for schema in schemas:

            if schema.get("@type") == "ItemList":

                products = schema.get("itemListElement", [])

                for product in products:

                    product_name = product.get("name")
                    product_link = product.get("url")

                    if product_name and product_link:

                        print(product_name)
                        print(product_link)

                        # INSERT INTO DB
                        cursor.execute("""
                            INSERT INTO shoes_products
                            (product_name, product_link)
                            VALUES (%s, %s)
                        """, (product_name, product_link))

                        db.commit()

    except Exception as e:
        print("ERROR :", e)

    time.sleep(2)



# CLOSE DB
cursor.close()
db.close()

print("\nDONE")

