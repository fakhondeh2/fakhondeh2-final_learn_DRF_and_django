from typing import Any
from django.conf import settings
from django.db.models import QuerySet
from django.http import HttpResponse, HttpRequest
from django.shortcuts import render
from django.views.generic.list import ListView

from shop.models import Book, Review


# Create your views here.

def shop_index(request):
    context = {}
    return HttpResponse("<h1>my shop</h1>")



def book_review_fbv(request,pk):

    # book = Book.objects.get(pk=pk)
    # reviews = book.review.all()
    reviews = Review.objects.all()
    reviews = reviews.filter(book_id=pk)
    context = {"review_book":reviews}
    return render(request,"book_review.html",context)



class book_review_cbv(ListView):
    template_name = 'book_review.html'
    model = Book
    context_object_name = 'book'



def show_site_name(request):
    return HttpResponse("<h1>my site name</h1>")