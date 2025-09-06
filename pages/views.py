from django.shortcuts import render
from .models import Login
from .forms import Loginform
# Create your views here.
def home(request):
    return render(request,'pages/home.html')
def form(request):
    if request.method == 'POST':
        username = request.POST.get('username')  # Get username from the form
        password = request.POST.get('password')  # Get password from the form
        data = Login(username=username, password=password)  # Create a new Login instance
        data.save()  # Save the data to the database
    return render(request, 'pages/form.html',{'lf':Loginform()})
