import wikipediaapi

wiki = wikipediaapi.Wikipedia(user_agent='wikipedia-cli (cardinalwhale@tutanota.com)', language='en')
page = wiki.page('Kazakhstan')
print("Page exists: %s" % page.exists())