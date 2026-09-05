import os

path = "library/templates/library/partials/book_list.html"
with open(path, "r") as f:
    content = f.read()

if '{% load i18n %}' not in content:
    content = '{% load i18n %}\n' + content

content = content.replace('My Books', '{% trans "My Books" %}')
content = content.replace('No Cover', '{% trans "No Cover" %}')
content = content.replace('In Library', '{% trans "In Library" %}')
content = content.replace('Lent', '{% trans "Lent" %}')
content = content.replace('Sold', '{% trans "Sold" %}')
content = content.replace('Wishlist', '{% trans "Wishlist" %}')
content = content.replace('No books found.', '{% trans "No books found." %}')
content = content.replace('Click "Add" to start your library.', '{% trans "Click \'Add\' to start your library." %}')

with open(path, "w") as f:
    f.write(content)
