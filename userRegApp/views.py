from django.shortcuts import render
from . import forms

# Create your views here.
def userRegView(request):
    form = forms.UserLoginForm()
    if request.method == 'POST':
        form = forms.UserLoginForm(request.POST)
        if form.is_valid():
            print('login successfully')
            print('username : ', form.cleaned_data['userName'])
            print('password : ', form.cleaned_data['password'])
    return render(request, 'userRegApp/form.html', {'form':form})