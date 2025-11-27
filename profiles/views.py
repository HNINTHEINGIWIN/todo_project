from django.shortcuts import render, redirect
from .models import Profile
from django.contrib.auth.decorators import login_required
from django import forms

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['full_name','bio','twitter']

def home(request):
    # simple top page showing site intro and links to 3 content areas
    return render(request,'home.html')

@login_required
def profile_view(request):
    profile = request.user.profile
    return render(request,'profile_view.html', {'profile':profile})

@login_required
def profile_edit(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile_view')
    else:
        form = ProfileForm(instance=profile)
    return render(request,'profile_edit.html', {'form':form})
