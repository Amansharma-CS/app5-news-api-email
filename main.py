import requests

api_key = "4f80d2fcfa204a3fb3f7d7c1f690a58b"
url = "https://newsapi.org/v2/everything?q=tesla&sortBy=publishedAt&apiKey=4f80d2fcfa204a3fb3f7d7c1f690a58b"

# make request
request = requests.get(url)

# get a dictionary with data
content = request.json()

# access the article tittles and description
print(content["articles"])
for article in content["articles"]:
    print(article["title"])
    print(article["description"])