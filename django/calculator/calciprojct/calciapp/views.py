from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, "index.html")

def result(request):
    n1 = int(request.POST['num1'])
    n2 = int(request.POST['num2'])
    # op = request.POST['operation']

    if 'add' in request.POST:
        res = n1+n2
    elif 'subtract' in request.POST:
        res = n1-n2
    elif 'multiply' in request.POST:
        res = n1*n2
    elif 'divide' in request.POST:
        res = n1/n2
    elif 'mod' in request.POST:
        res = n1%n2

    return render(request, "result.html",{'res':res})