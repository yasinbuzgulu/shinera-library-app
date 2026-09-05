from django.utils.translation import gettext_lazy as _
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    color_code = models.CharField(max_length=7, default="#FFFFFF", help_text="Hex color code, e.g., #FF0000")

    class Meta:
        verbose_name_plural = "Genres"

    def __str__(self):
        return self.name

class Book(models.Model):
    class StatusChoices(models.TextChoices):
        IN_LIBRARY = 'IL', _('In Library')
        LENT = 'LE', _('Lent')
        SOLD = 'SO', _('Sold')
        WISHLIST = 'WL', _('Wishlist')

    class ConditionChoices(models.TextChoices):
        NEW = 'NW', _('New')
        GOOD = 'GD', _('Good')
        FAIR = 'FR', _('Fair')
        POOR = 'PR', _('Poor')

    title = models.CharField(_('Title'), max_length=255)
    author = models.CharField(_('Author'), max_length=255)
    isbn = models.CharField(_('ISBN'), max_length=17, blank=True)
    page_count = models.PositiveIntegerField(_('Page count'), null=True, blank=True)
    publisher = models.CharField(_('Publisher'), max_length=255, blank=True)
    
    status = models.CharField(
        _('Status'),
        max_length=2,
        choices=StatusChoices.choices,
        default=StatusChoices.IN_LIBRARY,
    )
    condition = models.CharField(
        _('Condition'),
        max_length=2,
        choices=ConditionChoices.choices,
        default=ConditionChoices.NEW,
    )
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, verbose_name=_('Genre'), null=True, blank=True, related_name='books')

    def __str__(self):
        return f"{self.title} by {self.author}"

class BookImage(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='book_images/')
    caption = models.CharField(max_length=255, blank=True)
    position = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('position', 'created_at', 'id')

    def __str__(self):
        return f"Image for {self.book.title}"

class BorrowRecord(models.Model):
    class StatusChoices(models.TextChoices):
        ACTIVE = 'AC', _('Active')
        RETURNED = 'RT', _('Returned')

    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='borrow_records')
    borrower_name = models.CharField(max_length=255)
    borrow_date = models.DateField()
    expected_return_date = models.DateField(null=True, blank=True)
    actual_return_date = models.DateField(null=True, blank=True)
    
    status = models.CharField(
        _('Status'),
        max_length=2,
        choices=StatusChoices.choices,
        default=StatusChoices.ACTIVE,
    )

    def __str__(self):
        return f"{self.book.title} borrowed by {self.borrower_name}"

class ReadingProgress(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reading_progresses')
    start_date = models.DateField(null=True, blank=True)
    finish_date = models.DateField(null=True, blank=True)
    current_page = models.PositiveIntegerField(default=0)
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        null=True, blank=True,
        help_text="Rating from 1 to 5"
    )
    review_notes = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Reading Progresses"

    def __str__(self):
        return f"Progress for {self.book.title}"
