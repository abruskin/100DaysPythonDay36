import requests
from datetime import datetime, date, timedelta

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
alpha_vantage_api_key = "LWVV8YA1WBY7ZGFS"
STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
news_api_key="5780ba19711a42fbaffcb5639de3ba08"



## STEP 1: Use https://newsapi.org/docs/endpoints/everything
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").
#HINT 1: Get the closing price for yesterday and the day before yesterday. Find the positive difference between the two prices. e.g. 40 - 20 = -20, but the positive difference is 20.
#HINT 2: Work out the value of 5% of yerstday's closing stock price.
# stock_params={
#     "function":"TIME_SERIES_DAILY",
#     "symbol":STOCK,
#     "apikey": alpha_vantage_api_key
# }
# stock_response = requests.get(STOCK_ENDPOINT, params=stock_params)
# stock_response.raise_for_status()
# print(stock_response.json())
# print(stock_response.json()["Time Series (Daily)"]["2025-04-11"]["4. close"])
#
#
# # yesterday = today-time delta(1)
#
#
# # print(yesterday)
# stock_close_prices=[]
# def get_stock_info():
#   today = date.today()
#
#   if today.weekday()==0:
#       today=today-timedelta(3)
#       stock_close_prices.append(stock_response.json()["Time Series (Daily)"][today]["4. close"])
#       today=today-timedelta(1)
#       stock_close_prices.append(stock_response.json()["Time Series (Daily)"][today]["4. close"])
#   elif today.weekday()==1:
#      today = today - timedelta(1)
#      stock_close_prices.append(stock_response.json()["Time Series (Daily)"][today]["4. close"])
#      today = today - timedelta(3)
#      stock_close_prices.append(stock_response.json()["Time Series (Daily)"][today]["4. close"])
#   else :
#       today = today - timedelta(1)
#       stock_close_prices.append(stock_response.json()["Time Series (Daily)"][today]["4. close"])
#
# get_stock_info()
# print(stock_close_prices)
# def difference_stock_prices():
#     return stock_close_prices[1]-stock_close_prices[0]
#
# def percent_change_stock_prices():
#     return difference_stock_prices()/stock_close_prices[0] * 100
#
# print(f"{STOCK} value changed by {difference_stock_prices()}, which represents a {percent_change_stock_prices()} percentage change.")
#
#


## STEP 2: Use https://newsapi.org/docs/endpoints/everything
# Instead of printing ("Get News"), actually fetch the first 3 articles for the COMPANY_NAME. 
#HINT 1: Think about using the Python Slice Operator
news_params={
    "q":"Tesla",
    "apiKey": news_api_key,
}
news_response=requests.get(NEWS_ENDPOINT, params=news_params)
news_response.raise_for_status()
three_articles=(news_response.json()["articles"][0:3])


## STEP 3: Use twilio.com/docs/sms/quickstart/python
# Send a separate message with each article's title and description to your phone number. 
#HINT 1: Consider using a List Comprehension.



#Optional: Format the SMS message like this: 
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

