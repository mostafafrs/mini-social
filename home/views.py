
from django.shortcuts import render
from .models import Articles
from django.views.generic import ListView , DeleteView , UpdateView , DetailView , CreateView
from django.urls import reverse_lazy


class ArticlesCreateView(CreateView):
    model = Articles
    fields = ('title', 'body' ) 
    template_name = "blog/new.html"

    def form_valid(self, form):
        form.instance.author = self.request.user  # پر کردن نویسنده با کاربر لاگین شده
        return super().form_valid(form)
class ArticlesListView(ListView):
    model = Articles
    template_name='blog/list.html'


class ArticlesMyListView(ListView):
    model = Articles
    template_name = "blog/my_article.html"

class ArticlesUpdateView(UpdateView):
    model = Articles
    fields = ('title', 'body')
    template_name = "blog/edit.html"  

class ArticlesDeleteView(DeleteView):
    model = Articles
    template_name = 'blog/delete.html'
    success_url = reverse_lazy('home') 
    
class ArticlesDetailView(DetailView):
    model = Articles
    template_name = 'blog/detail.html'