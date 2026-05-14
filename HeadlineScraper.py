import requests
from bs4 import BeautifulSoup
try: 
    response = requests.get('https://news.ycombinator.com/news')
    if response.status_code != 200:
        print(f"something went wrong with the connection, maybe the link was written incorrectly?")
        quit()
    print(f"status code: {response.status_code}")
    soup = BeautifulSoup(response.text, 'html.parser')

    result = soup.find_all(class_="titleline")
except Exception as e:
    print(f"Uh oh! {e}")


for title in result:
    try:
        position = title.contents[0]
        print(f"{position.contents[0]} at:")
        print(position.get('href'))
        print()
    except Exception as e:
        print(f"something went wrong with {title}")
