with open("library/models.py", "r") as f:
    content = f.read()

if "gettext_lazy" not in content:
    content = "from django.utils.translation import gettext_lazy as _\n" + content

content = content.replace("'In Library'", "_('In Library')")
content = content.replace("'Lent'", "_('Lent')")
content = content.replace("'Sold'", "_('Sold')")
content = content.replace("'Wishlist'", "_('Wishlist')")

content = content.replace("'New'", "_('New')")
content = content.replace("'Good'", "_('Good')")
content = content.replace("'Fair'", "_('Fair')")
content = content.replace("'Poor'", "_('Poor')")

content = content.replace("'Active'", "_('Active')")
content = content.replace("'Returned'", "_('Returned')")

with open("library/models.py", "w") as f:
    f.write(content)
