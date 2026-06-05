import wikipediaapi, sys, climage, urllib.request, urllib.error, os, PIL

wiki = wikipediaapi.Wikipedia(user_agent='wikipedia-cli (cardinalwhale@tutanota.com)', language='en')
while True:
    try:
        print("Welcome to wikipedia-cli! Please enter the exact name of the article you want to read in the terminal.")
        page = wiki.page(input())
        imgs = page.images
        if page.exists():
            infos = page.images.imageinfo()
            for title, info_list in infos.items():
                if info_list:
                    info = info_list[0]
                    if page.title.lower() in title.lower():
                        temp_filename = "temp_image"
                        url = info.url

                        # Define a standard browser User-Agent header
                        headers = {
                            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                        }

                        try:
                            # Create the request object with custom headers
                            if url is None:
                                print("Image URL not available.")
                                continue
                            req = urllib.request.Request(url, headers=headers)
                            
                            # Open the URL and save the image data
                            with urllib.request.urlopen(req) as response:
                                with open("downloaded_image", "wb") as f:
                                    f.write(response.read())
                 
                            try:
                                output = climage.convert("downloaded_image", is_unicode=True)
                                print(output)
                                os.remove("downloaded_image")
                            except PIL.UnidentifiedImageError as e:
                                print("Can't show the image")
                                os.remove("downloaded_image")

                        except urllib.error.HTTPError as e:
                            print(f"HTTP Error encountered: {e.code} - {e.reason}")
                        break
            print(f"Title of the page: {page.title}")
            print(f"Summary: {page.summary}")
            f_text = input("Do you want to read the full text? (y/n)")
            if f_text == "y":
                print(page.text)
                print("\nExiting utility. Goodbye!")
                sys.exit(0)
            elif f_text == "n":
                try:
                    num_of_lines = int(input("Please enter the number of lines that you want to read:"))
                    print(page.text[0:num_of_lines*80])
                except ValueError:
                    print("You have to enter the number of lines. Please try again.")
            else:
                print("Please enter the correct symbol and try again.")
        else:
            print("Sorry, the page doesn't exist. Please try again.")
    except (KeyboardInterrupt, EOFError):
        # Gracefully handle Ctrl+C or Ctrl+D shortcuts without crashing
        print("\nExiting utility. Goodbye!")
        sys.exit(0)
