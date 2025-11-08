from django.shortcuts import render,redirect
from django.views import View
from movieapp.forms import RegisterForm,LoginForm,AddMovieForm
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from movieapp.models import Movie

# Create your views here.
class UserRegisterView(View):
    def get(self,request):
        form=RegisterForm()
        return render(request,"register.html",{"form":form})
    def post(self,request):
        form_instance=RegisterForm(request.POST)
        if form_instance.is_valid():
            res = User.objects.create_user(**form_instance.cleaned_data)
            if res:
                return redirect("login")
            else:
                return redirect("register")

class UserLoginView(View):
    def get(self,request):
        form=LoginForm()
        return render(request,"login.html",{"form":form})
    
    def post(self,request):
        username=request.POST.get("username")
        password=request.POST.get("password")
        res = authenticate(request,username=username,password=password)
        if res:
            login(request,res)
            return redirect("home")
        else:
            return redirect("login")
        
class HomeView(View):
    def get(self,request):
        movie=Movie.objects.all()
        return render(request,"home.html",{"movie":movie})
    
class AddMovieView(View):
    def get(self,request):
        form=AddMovieForm()
        return render(request,"addmovie.html",{"form":form})
    
    def post(self,request):
        form_instance=AddMovieForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect("home")
        else:
            return redirect("add")
        
class UpdateView(View):
    def get(self,request,**kwargs):
        movie_instance=Movie.objects.get(id=kwargs.get("id"))
        form=AddMovieForm(instance=movie_instance)
        return render(request,"update.html",{"form":form})
    def post(self,request,**kwargs):
        movie_instance=Movie.objects.get(id=kwargs.get("id"))
        form_instance=AddMovieForm(request.POST,request.FILES,instance=movie_instance)
        if form_instance.is_valid():
            form_instance.save()
            return redirect("home")
        else:
            return redirect("update")
        
class DeleteView(View):
    def get(self,request,**kwargs):
        movie=Movie.objects.get(id=kwargs.get("id"))
        movie.delete()
        return redirect("home")
    
class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect("login")
