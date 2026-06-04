import wikipediaapi

print("Welcome to wikipedia-cli! Please enter the exact name of the article you want to read in the terminal.")
wiki = wikipediaapi.Wikipedia(user_agent='wikipedia-cli (cardinalwhale@tutanota.com)', language='en')
page = wiki.page(input())
if page.exists():
    print(f"Title of the page: {page.title}")
    print(f"Summary: {page.summary}")
else:
    print("Sorry, the page doesn't exist. Please try again.")