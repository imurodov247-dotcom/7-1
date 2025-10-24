from django.shortcuts import render
from django.http import HttpResponse,HttpRequest
from . import views
from django.views import View
from django.views.generic import TemplateView

# Create your views here.
def index(request):
    return HttpResponse("<h1> Hello World! </h1>")


class IndexView(View):
    def get (self,request):
        return render(request,"core/index.html")
    
    def post(self,request):
        return HttpResponse("Postdan")
    
class HomeView(TemplateView):
    template_name = 'core/index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # context = super().get_context_data(**kwargs)
        context["ism"] = 'Aziz'
        return context
                