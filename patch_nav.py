with open("library/templates/library/base.html", "r") as f:
    content = f.read()

content = content.replace(
    '<!-- Search -->\n            <button hx-get="{% url \'library:search\' %}"',
    '<!-- Search -->\n            <button data-tour="search-btn" hx-get="{% url \'library:search\' %}"'
)
content = content.replace(
    '<!-- Add Book -->\n            <button hx-get="{% url \'library:add_book\' %}"',
    '<!-- Add Book -->\n            <button data-tour="add-book-btn" hx-get="{% url \'library:add_book\' %}"'
)
content = content.replace(
    '<!-- Profile -->\n            <button hx-get="{% url \'library:profile\' %}"',
    '<!-- Profile -->\n            <button data-tour="profile-btn" hx-get="{% url \'library:profile\' %}"'
)

with open("library/templates/library/base.html", "w") as f:
    f.write(content)
