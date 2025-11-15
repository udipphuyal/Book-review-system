from django.contrib import admin
from book.models import Book
# Register your models here.
@admin.register(Book)
class  Bookadmin(admin.ModelAdmin):
    list_display=('title','author','isbn')