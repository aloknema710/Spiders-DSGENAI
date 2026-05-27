from django.shortcuts import render

def index(request):
    return render(request, "index.html")

def contact(request):
    return render(request, "contact.html")

def about(request):
    return render(request, "about.html")

def profile(request):
    return render(request, "profile.html",{"Name":"Shubham"})
    
def dtl(request):
    mydict = {
        "name1":"Python",
        "cars":["Aston Martin","Lambo","Mustang","Mercedes","Audi","BMW"],
        "car_details" : [
            {
                "name": "Aston Martin",
                "color": "Red",
                "price": "3.5 Cr",
                "rating": 4.8
            },
            {
                "name": "Lamborghini",
                "color": "Yellow",
                "price": "4.2 Cr",
                "rating": 4.9
            },
            {
                "name": "Mustang",
                "color": "Blue",
                "price": "80 Lakh",
                "rating": 4.7
            },
            {
                "name": "Mercedes",
                "color": "Black",
                "price": "1.2 Cr",
                "rating": 4.6
            },
            {
                "name": "Audi",
                "color": "White",
                "price": "90 Lakh",
                "rating": 4.5
            },
            {
                "name": "BMW",
                "color": "Grey",
                "price": "1 Cr",
                "rating": 4.6
            }
        ]
    }
    return render(request, "dtl.html",mydict)

def static(request):
    return render(request, "static.html")