from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TaskForm
from django.core.paginator import Paginator

@login_required
def task_list(request):
    qs = Task.objects.filter(user=request.user)
    status = request.GET.get('status')
    if status == 'incomplete': qs = qs.filter(completed=False)
    elif status == 'complete': qs = qs.filter(completed=True)
    paginator = Paginator(qs, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request,'task_list.html', {'tasks': page_obj, 'status':status})

@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            t = form.save(commit=False)
            t.user = request.user
            t.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request,'task_form.html', {'form':form, 'is_edit':False})

@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request,'task_form.html', {'form':form,'is_edit':True,'task':task})

@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request,'task_confirm_delete.html', {'task':task})
