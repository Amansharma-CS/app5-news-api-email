import requests
from send_email import send_email
api_key = "4f80d2fcfa204a3fb3f7d7c1f690a58b"
url = "https://newsapi.org/v2/everything?q=tesla&sortBy=publishedAt&apiKey=4f80d2fcfa204a3fb3f7d7c1f690a58b&language=en"

# make request
request = requests.get(url)

# get a dictionary with data
content = request.json()

# access the article tittles and description
body=""
for article in content["articles"][0:20]:
    title = article.get("title", "")
    description = article.get("description", "")
    if title:  # Only add articles that have a title
        body+= f"{title}\n{description}\n{url}\n\n"

body= body.encode('utf-8')
send_email(message=body)