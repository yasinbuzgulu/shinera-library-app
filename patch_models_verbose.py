with open("library/models.py", "r") as f:
    content = f.read()

# Replace fields with verbose_name
content = content.replace("title = models.CharField(max_length=255)", "title = models.CharField(_('Title'), max_length=255)")
content = content.replace("author = models.CharField(max_length=255)", "author = models.CharField(_('Author'), max_length=255)")
content = content.replace("isbn = models.CharField(\"ISBN\", max_length=17, blank=True)", "isbn = models.CharField(_('ISBN'), max_length=17, blank=True)")
content = content.replace("page_count = models.PositiveIntegerField(null=True, blank=True)", "page_count = models.PositiveIntegerField(_('Page count'), null=True, blank=True)")
content = content.replace("publisher = models.CharField(max_length=255, blank=True)", "publisher = models.CharField(_('Publisher'), max_length=255, blank=True)")

content = content.replace("status = models.CharField(", "status = models.CharField(\n        _('Status'),")
content = content.replace("condition = models.CharField(", "condition = models.CharField(\n        _('Condition'),")
content = content.replace("genre = models.ForeignKey(Genre, on_delete=models.SET_NULL", "genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, verbose_name=_('Genre')")

with open("library/models.py", "w") as f:
    f.write(content)
