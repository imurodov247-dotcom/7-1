from django.urls import path
from . import views


urlpatterns = [
    path("",views.HelloView.as_view(),name='book'),
    path("",views.BookListView.as_view(),name='index'),
    path("",views.HellloView.as_view(),name='home'),
    path("",views.HomePageView.as_view(),name='index'),
    path("book_list/",views.BookListView.as_view(),name='index'),
    
    

    
    
]

