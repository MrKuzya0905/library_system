from django.contrib import admin

from .models import Author, Book, Reader, Loan

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'birth_year')
    search_fields = ('name', 'country')
    ordering = ('name',)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'pages', 'publication_year', 'is_available')
    list_filter = ('is_available', 'publication_year', 'author')
    search_fields = ('title', 'author__name', 'isbn')
    ordering = ('-publication_year',)

@admin.register(Reader)
class ReaderAdmin(admin.ModelAdmin):
    list_display = ('name', 'email')
    search_fields = ('name', 'email')
    ordering = ('name',)

@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ('reader', 'book', 'loan_date', 'return_date')
    list_filter = ('loan_date', 'return_date')
    search_fields = ('reader__name', 'book__title')
    ordering = ('-loan_date',)

