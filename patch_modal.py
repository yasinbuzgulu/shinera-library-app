path = "library/templates/library/partials/add_book_modal.html"
with open(path, "r") as f:
    content = f.read()

if '{% load i18n %}' not in content:
    content = '{% load i18n %}\n' + content

content = content.replace("Add New Book", '{% trans "Add New Book" %}')
content = content.replace("Scan Barcode", '{% trans "Scan Barcode" %}')
content = content.replace("Stop", '{% trans "Stop" %}')
content = content.replace("Fetch Info", '{% trans "Fetch Info" %}')
content = content.replace("Book Details", '{% trans "Book Details" %}')
content = content.replace("Cancel", '{% trans "Cancel" %}')
content = content.replace("Save Book", '{% trans "Save Book" %}')

with open(path, "w") as f:
    f.write(content)
