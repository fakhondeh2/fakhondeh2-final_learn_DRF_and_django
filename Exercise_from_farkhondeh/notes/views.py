from django.shortcuts import render
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView


from notes.models import Notes


# Create your views here.

class NotesListView_cbv(ListView):
    model = Notes
    template_name = "note_list.html"


def NotesListView_fbv(request):
    notes = Notes.objects.all()
    context = {'notes': notes}
    return render(request,"note_list.html",context)


class NotesDetailView_cbv(DetailView):
    model = Notes
    template_name = "note_detail.html"


def NotesDetailtView_fbv(request,pk):
    note = Notes.objects.filter(id=pk)
    context = {'note': note}
    return render(request,"note_detail.html",context)