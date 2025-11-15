import requests
    
newsapi_categories = [
    {"business": "Business"},
    {"entertainment": "Entertainment"},
    {"general": "General"},
    {"health": "Health"},
    {"science": "Science"},
    {"sports": "Sports"},
    {"technology": "Technology"},
]

newsapi_countries = [
    {"ae": "United Arab Emirates"},
    {"ar": "Argentina"},
    {"at": "Austria"},
    {"au": "Australia"},
    {"be": "Belgium"},
    {"bg": "Bulgaria"},
    {"br": "Brazil"},
    {"ca": "Canada"},
    {"ch": "Switzerland"},
    {"cn": "China"},
    {"co": "Colombia"},
    {"cu": "Cuba"},
    {"cz": "Czech Republic"},
    {"de": "Germany"},
    {"eg": "Egypt"},
    {"fr": "France"},
    {"gb": "United Kingdom"},
    {"gr": "Greece"},
    {"hk": "Hong Kong"},
    {"hu": "Hungary"},
    {"id": "Indonesia"},
    {"ie": "Ireland"},
    {"il": "Israel"},
    {"in": "India"},
    {"it": "Italy"},
    {"jp": "Japan"},
    {"kr": "South Korea"},
    {"lt": "Lithuania"},
    {"lv": "Latvia"},
    {"ma": "Morocco"},
    {"mx": "Mexico"},
    {"my": "Malaysia"},
    {"ng": "Nigeria"},
    {"nl": "Netherlands"},
    {"no": "Norway"},
    {"nz": "New Zealand"},
    {"ph": "Philippines"},
    {"pl": "Poland"},
    {"pt": "Portugal"},
    {"ro": "Romania"},
    {"rs": "Serbia"},
    {"ru": "Russia"},
    {"sa": "Saudi Arabia"},
    {"se": "Sweden"},
    {"sg": "Singapore"},
    {"si": "Slovenia"},
    {"sk": "Slovakia"},
    {"th": "Thailand"},
    {"tr": "Turkey"},
    {"tw": "Taiwan"},
    {"ua": "Ukraine"},
    {"us": "United States"},
    {"ve": "Venezuela"},
    {"za": "South Africa"}
]

def start():

    for i in range(len(newsapi_categories)):
        for values in newsapi_categories[i].values():
            print(f"{i+1}. {values}")
    try:
        choice = int(input("\nEnter the number corresponding to your choice: "))
        category = list(newsapi_categories[choice-1].keys())[0]
    except ValueError:
        es = input("Invalid input. You have to enter a number. Want to try again? (y/n): ")
        if es.lower() == 'y':
            start()
        else:
            print("Exiting the application. Goodbye!")
            exit()
    

    for i in range(len(newsapi_countries)):    
        for values in newsapi_countries[i].values():
            print(f"{i+1}. {values}")
    try:
        choice = int(input("\nEnter the number corresponding to your choice: "))
        country = list(newsapi_countries[choice-1].keys())[0]
    except ValueError:
        es = input("Invalid input. You have to enter a number. Want to try again? (y/n): ")
        if es.lower() == 'y':
            start()
        else:
            print("Exiting the application. Goodbye!")
            exit()
    
    api_key = input("Now this program is already loaded with an api, but please use your own api key as it can get rate limited.\nFind more info on- 'https://newsapi.org/'\nEnter your valid NewsAPI.org API key (Optional, press 'Enter' to skip it if you want.): ")
    if api_key.strip() == "":
        api_key  = "617242fa6fc04de2a0644b5e4da5249e"
    return country, category, api_key

def newsFetch():

    country, category, api_key = start()

    if category == "default":
        return None

    param = {"country": country, "category": category, "apiKey": api_key}
    url = "https://newsapi.org/v2/top-headlines"
    try:
        news = requests.get(url, params=param).json()

    except requests.exceptions.RequestException:
        print("Network error or invalid API key. Please ensure Network connection and API key validity.")
        exit()
     
    return news

def main():

    print(f"Welcome to the News App!\n We have variety of news articles for you. Select one of the catergories below to get started:\n")
    news = newsFetch()

    if int(news["totalResults"]) == 0:
        print("No news articles found for the selected category and country. Try again later.\n")
        inp = input(" Would you like to select a different category or country? (y/n): ")
        if inp.lower() == 'y':
            main()
        else:
            print("Exiting the application. Goodbye!")
            exit()
    else:
        for i in range(len(news["articles"])):
            print(f"\nArticle {i+1}:\n")
            print(f"Title: {news['articles'][i]['title']}\n")
            print(f"Published At: {news['articles'][i]['publishedAt']}\n")
            print(f"Description: {news['articles'][i]['description']}\n")
            print(f"Content: {news['articles'][i]['content']}\n")
            print(f"Find more on: {news['articles'][i]['url']}\n")
            print(f"Source: {news['articles'][i]['source']['name']}\n")
            print(f"Author: {news['articles'][i]['author']}\n")
            print("--------------------------------------------------")

if __name__ == "__main__":
    main()
