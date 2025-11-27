from django.shortcuts import render, redirect, get_object_or_404
from .models import Article
from .forms import ArticleForm
from django.contrib.auth.decorators import login_required

def article_list(request):
    qs = Article.objects.all()
    return render(request,'article_list.html', {'articles':qs})

def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request,'article_detail.html', {'article':article})

@login_required
def article_create(request):
    if request.method=='POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            a = form.save(commit=False)
            a.author = request.user
            a.save()
            return redirect('article_list')
    else:
        form = ArticleForm()
    return render(request,'article_form.html', {'form':form})

@login_required
def article_edit(request, pk):
    a = get_object_or_404(Article, pk=pk, author=request.user)
    if request.method=='POST':
        form = ArticleForm(request.POST, instance=a)
        if form.is_valid():
            form.save()
            return redirect('article_detail', pk=a.pk)
    else:
        form = ArticleForm(instance=a)
    return render(request,'article_form.html', {'form':form, 'is_edit':True})

@login_required
def article_delete(request, pk):
    a = get_object_or_404(Article, pk=pk, author=request.user)
    if request.method=='POST':
        a.delete()
        return redirect('article_list')
    return render(request,'article_confirm_delete.html', {'article':a})
