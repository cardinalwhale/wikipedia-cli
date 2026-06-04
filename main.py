import wikipediaapi, sys
from rich import print

wiki = wikipediaapi.Wikipedia(user_agent='wikipedia-cli (cardinalwhale@tutanota.com)', language='en')
while True:
    try:
        print("Welcome to wikipedia-cli! Please enter the exact name of the article you want to read in the terminal.")
        page = wiki.page(input())
        if page.exists():
            print(f"[bold magenta]Title of the page[/bold magenta]: {page.title}")
            print(f"[bold magenta]Summary:[/bold magenta] {page.summary}")
            f_text = input("Do you want to read the full text? (y/n)")
            if f_text == "y":
                print(page.text)
            elif f_text == "n":
                sys.exit(0)
            else:
                print("Please enter the correct symbol and try again.")
        else:
            print("Sorry, the page doesn't exist. Please try again.")
    except (KeyboardInterrupt, EOFError):
        # Gracefully handle Ctrl+C or Ctrl+D shortcuts without crashing
        print("\nExiting utility. Goodbye!")
        sys.exit(0)
