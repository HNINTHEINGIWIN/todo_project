from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .forms import ContactForm
from django.conf import settings
import os

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            subject = f"[Site Contact] {cd['subject']} (from {cd['name']})"
            body = f"From: {cd['name']} <{cd['email']}>\n\n{cd['message']}"
            # 送信先は環境変数か settings 側で指定してください
            recipient = [os.environ.get('CONTACT_RECEIVER', 'your-email@example.com')]
            send_mail(subject, body, cd['email'], recipient)
            return redirect('contact_done')
    else:
        form = ContactForm()
    return render(request,'contact_form.html', {'form':form})

def contact_done(request):
    return render(request,'contact_done.html')
