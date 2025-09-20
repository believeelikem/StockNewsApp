import requests
import datetime as dt
from twilio.rest import Client
import os

# today = datetime.datetime.now()
# print(today.day - 2)

twilio_sid = os.environ.get("TWILIO_ACCOUNT_SID")
twilio_auth_token = auth_token = os.environ.get("TWILIO_AUTH_TOKEN")

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

api_key = os.environ.get("api_key")

endpoint = "https://www.alphavantage.co/query"
params = {
    "function": "TIME_SERIES_DAILY", "symbol": f"{STOCK}", "apikey": F"{api_key}"
}




response = requests.get(url=endpoint,params=params)
response.raise_for_status()
data = response.json()

## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

daily_stokcs = data["Time Series (Daily)"]

lst_daily_stocks = list(daily_stokcs.items())[:2]
yesterday_val = float(lst_daily_stocks[0][1]["4. close"])
day_before_yesterday_val = float(lst_daily_stocks[1][1]["4. close"])

percentage_diff = abs(((yesterday_val - day_before_yesterday_val) / yesterday_val ) * 100 )
print(percentage_diff)

if percentage_diff >= 2:

    api_key_2 = "412cb094fe6b4db2808cf4f40dbeb631"
    endpoint_2 = "https://newsapi.org/v2/everything"
    params2 = {
        "apiKey":api_key_2,
        "qInTitle": COMPANY_NAME,
    }
    response_2 = requests.get(endpoint_2,params=params2)
    three_articles = response_2.json()["articles"][:3]
    print(three_articles)

    formatted_articles = [f"headline:{article['title']}. \nBrief: {article['description']}" for article in three_articles]
    print(formatted_articles)


    client = Client(twilio_sid,twilio_auth_token)

    for news in formatted_articles:
        client.messages.create(
            body=news,
            from_="+14143489681",
            to="+233248575938"
        )

## STEP 2: Use https://newsapi.org
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 



## STEP 3: Use https://www.twilio.com
# Send a seperate message with the percentage change and each article's title and description to your phone number. 


# Optional: Format the SMS message like this:
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""
