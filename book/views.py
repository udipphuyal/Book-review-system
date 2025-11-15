from django.shortcuts import render,redirect
from book.models import Book
from book.forms import Bookform
from django.contrib import messages
# Create your views here.

def book_create(req):
    if req.method=='POST':
        form=Bookform(req.POST)
        if form.is_valid():
            form.save()
            messages.success(req,'Book created successfully')
        return redirect('book-create')

    else:
        form=Bookform()
    return render(req,'book/book_form.html',{'form':form})

def book_list(req):
    genre=req.GET.get('genre')
    if genre:
        books=Book.objects.filter(genre=genre).order_by('-created_at')
    else:
      books=Book.objects.all().order_by('-created_at')
    return render(req, 'book/book_list.html',{'books':books})

def book_detail(req,pk):
    book=Book.objects.get(pk=pk)
    return render(req, 'book/book_detail.html',{'book':book})

def book_update(req,pk):
    book=Book.objects.get(pk=pk)
    if req.method=='POST':
        form=Bookform(req.POST,instance=book)
        if form.is_valid():
            form.save()
            messages.success(req,'Book updated sucessfully')
            return redirect('book-update',pk=book.pk)
    else:
        form=Bookform(instance=book)
    return render(req,'book/book_form.html',{'form':form})

def book_delete(req,pk):
    book=Book.objects.get(pk=pk)
    book.delete()
    messages.success(req,'Book has been deleted')

    return redirect('book_list')


