import json
from urllib.request import urlopen

URL = "https://www.gov.uk/bank-holidays.json"

with urlopen(URL) as response:
    data = json.load(response)

for event in data["england-and-wales"]["events"]:
    if event["date"].startswith("2027"):
        print(f"{event['date']} - {event['title']}")
