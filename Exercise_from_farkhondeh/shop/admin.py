from django.contrib import admin

from shop.models import Book, Review, Author

# Register your models here.


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = ['__str__','isbn', 'price','author']



@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['__str__','book','rating', 'created_at']



@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['__str__','name','bio']