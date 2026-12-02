from django.urls import path
from . import views
urlpatterns = [
    path('' , views.ArticlesListView.as_view() , name='home'),
    path('new/', views.ArticlesCreateView.as_view() , name = 'new'),
    path('edit/<int:pk>', views.ArticlesUpdateView.as_view() , name = 'edit'),
    path('delete/<int:pk>', views.ArticlesDeleteView.as_view() , name = 'delete'),
    path('detail/<int:pk>', views.ArticlesDetailView.as_view(), name='detail'),
    path('my/', views.ArticlesMyListView.as_view(), name='my_list'),
]
