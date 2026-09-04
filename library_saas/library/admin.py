from django.contrib import admin
from .models import Genre, Book, BookImage, BorrowRecord, ReadingProgress

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'color_code')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)

class BookImageInline(admin.TabularInline):
    model = BookImage
    extra = 1

class BorrowRecordInline(admin.TabularInline):
    model = BorrowRecord
    extra = 0

class ReadingProgressInline(admin.StackedInline):
    model = ReadingProgress
    extra = 0

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'genre', 'status', 'condition', 'page_count')
    list_filter = ('status', 'condition', 'genre')
    search_fields = ('title', 'author', 'isbn')
    inlines = [BookImageInline, BorrowRecordInline, ReadingProgressInline]
    fieldsets = (
        (None, {
            'fields': ('title', 'author', 'isbn', 'genre', 'publisher', 'page_count')
        }),
        ('Status & Condition', {
            'fields': ('status', 'condition')
        }),
    )

@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ('book', 'borrower_name', 'borrow_date', 'expected_return_date', 'status')
    list_filter = ('status', 'borrow_date')
    search_fields = ('borrower_name', 'book__title')

@admin.register(ReadingProgress)
class ReadingProgressAdmin(admin.ModelAdmin):
    list_display = ('book', 'start_date', 'finish_date', 'current_page', 'rating')
    list_filter = ('rating', 'start_date')
    search_fields = ('book__title',)
