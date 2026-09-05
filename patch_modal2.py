path = "library/templates/library/partials/add_book_modal.html"
with open(path, "r") as f:
    content = f.read()

replacements = {
    '>Title<': '>{% trans "Title" %}<',
    '>Author<': '>{% trans "Author" %}<',
    '>Page Count<': '>{% trans "Page count" %}<',
    '>Publisher<': '>{% trans "Publisher" %}<',
    '>Status<': '>{% trans "Status" %}<',
    '>Condition<': '>{% trans "Condition" %}<',
    
    '>In Library<': '>{% trans "In Library" %}<',
    '>Wishlist<': '>{% trans "Wishlist" %}<',
    '>Lent<': '>{% trans "Lent" %}<',
    '>Sold<': '>{% trans "Sold" %}<',
    
    '>New<': '>{% trans "New" %}<',
    '>Good<': '>{% trans "Good" %}<',
    '>Fair<': '>{% trans "Fair" %}<',
    '>Poor<': '>{% trans "Poor" %}<',
}

for old, new in replacements.items():
    content = content.replace(old, new)

with open(path, "w") as f:
    f.write(content)
