with open("library/templates/library/partials/profile.html", "r") as f:
    content = f.read()

content = content.replace('Profile', '{% trans "Profile" %}')
content = content.replace('Library Stats', '{% trans "Library Stats" %}')
content = content.replace('Total Books', '{% trans "Total Books" %}')
content = content.replace('Reading', '{% trans "Reading" %}')

with open("library/templates/library/partials/profile.html", "w") as f:
    f.write(content)
