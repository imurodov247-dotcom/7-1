from django.shortcuts import render
from django.http import HttpResponse,HttpRequest
from . import views
from django.views import View
from django.views.generic import TemplateView,ListView
from datetime import datetime
from .models import Book

# Create your views here.
def index(request):
    return HttpResponse("<h1> Hello World! </h1>")


class HelloView(View):
    def get (self,request):
        return render(request,"core/index.html")
    
    def post(self,request):
        return HttpResponse(" “Hello from Class-Based View!” ")
    
class HellloView(TemplateView):
    template_name = 'core/index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # context = super().get_context_data(**kwargs)
        context["ism"] = 'Alisher'
        return context
                

class HomePageView(TemplateView):
    template_name = 'core/home.html' 

    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = "Welcome Home!"
        context['show_time'] = datetime.now()  
        return context
    
    
class BookListView(ListView):
    model = Book
    template_name = 'core/book_list.html'
    context_object_name = 'books'
    
    # def get_queryset(self):
    #     return super().get_queryset().order_by('published_date')
    
    
    def get_queryset(self):
        author = super().get_queryset().filter(author = 'John')
        if author:
            return author
        return super().get_queryset()
    
    
    
    
        
 

    