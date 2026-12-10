from django.contrib import admin

from shop.models import Book, Review, Author, Profile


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


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['__str__','date_of_birth','author_name']

    def author_name(self,obj):
        if hasattr(obj,'author'):
            return obj.author.name
        else:
            return 'No Author'