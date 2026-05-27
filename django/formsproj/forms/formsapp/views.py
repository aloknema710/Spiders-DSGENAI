from django.shortcuts import render
from formsapp import forms

# Create your views here.
def index(request):
    form = forms.EmployeeForm()
    if request.method == 'POST':
        form = forms.EmployeeForm(request.POST)

        if form.is_valid():
            print('validation success')
            print(form.cleaned_data['name'])
            print(form.cleaned_data['age'])
            print(form.cleaned_data['phone'])
            print(form.cleaned_data['salary'])

    return render(request,'index.html',{'form': form})