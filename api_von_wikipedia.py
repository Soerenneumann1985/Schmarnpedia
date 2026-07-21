import wikipediaapi



def get_random_articels(limit=5):
    wiki_wiki = wikipediaapi.Wikipedia(user_agent='MyProjectName (merlin@example.com)', language='en')

    pages = wiki_wiki.random(limit=limit)
    return pages



def get_page_summary(page):
    return page.summary




def random_wiki_articels_title(limit):
    # summary()
    pages = get_random_articels(limit)
    articels = []

    for page in pages.values():
        articels.append(page.title)
    return articels



if __name__ == '__main__':
    titles = random_wiki_articels_title(5)
    for title in titles:
        print(f"=== {title} ===")
