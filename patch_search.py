with open("library/templates/library/partials/search.html", "r") as f:
    content = f.read()

content = content.replace('Search Library', '{% trans "Search Library" %}')
content = content.replace('Search by title, author, or ISBN...', '{% trans "Search by title, author, or ISBN..." %}')
content = content.replace('Start typing to search your collection.', '{% trans "Start typing to search your collection." %}')

with open("library/templates/library/partials/search.html", "w") as f:
    f.write(content)
