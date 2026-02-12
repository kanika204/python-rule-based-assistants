#user_msg = input("Enter your message:").lower()
#corpus - dataset which have all possible user messages
from datetime import datetime
import webbrowser
import requests
greet_msg = ["hi", "hello", "hey" , "greetings", "good morning", "good afternoon"]
date_msg = ["what is the date today?", "tell me today's date", "date today"]
time_msg = ["what is the time now?", "tell me the current time", "time now"]
news_msgs = ["give me the latest news", "tell me the news", "what's the news today?", "news update"]
#open_browser_msg = ["open browser", "launch browser", "start web browser" , "open google", "open youtube",  "open facebook", "open twitter"]
def get_news():
    URL = "https://newsapi.org/v2/top-headlines?country=us&apiKey=695e07af402f4b119f0703e9b19f4683"
    responses = requests.get(URL)
    data = responses.json()
    articles = data['articles']
    for i in range(len(articles)):
        print(articles[i]['title'])

chat = True
#if user_msg == "hi" or user_msg == "hello" or user_msg == "hey":
while chat:
    user_msg = input("Enter your message:").lower()

    if user_msg in greet_msg:
        print("Hello user.  how may I help you?")
    elif user_msg in date_msg:
        print(f"Today's date is : {datetime.now().date()}")
    elif user_msg in time_msg:
        current_time = datetime.now().time()
        print("Time is :" , current_time.strftime("%I:%M:%S %p"))
    elif "open" in user_msg:
        website_name = user_msg.split()[-1]
        webbrowser.open(f"https://www.{website_name}.com")
    elif "calculate" in user_msg:
        expression = user_msg.split()[-1]
        result = eval(expression)
        print("Result is :",result)
    elif user_msg in news_msgs:
        get_news()
    elif user_msg == "bye":
        print("Goodbye! Have a great day!")
        chat = False
    else:
        print("I didn't understand that. Please try again.")