from django.shortcuts import render
from django.views.generic import View
# Create your views here.


#two types of views
# 1)function based view
# 2)class based view --because of inheritance,encapsulation etc..

class HelloWorldView(View):
    def get(self,request,*args,**kwargs):
        return render(request,"helloworld.html")
    

class GoodMorningView(View):
    def get(self,request,*args,**kwargs):
        return render(request,"morning.html")


class GoodAfterNoonView(View):
    def get(self,request,*args,**kwargs):
        return render(request,'goodafternoon.html')
    

class GoodEveningView(View):
    def get(self,request,*args,**kwargs):
        return render(request,'goodvening.html')
 
class GoodNightView(View):
    def get(self,request,*args,**kwargs):
        return render(request,'goodnight.html')
    

class selfIntroView(View):
    def get(self,request,*args,**kwargs):
        data={
            "name":"renya",
            "age":29,
            "qualification":"btech",
            "course":"computer science",
            "contact":5634563483
        }
        return render(request,'selfintro.html',data)
    
class MamootyView(View):
    def get(self,request,*args,**kwargs):
        return render(request,'mamooty.html')
    
class VineethView(View):
    def get(self,request,*args,**kwargs):
        return render(request,'vineeth.html')
    
class DulqarView(View):
    def get(self,request,*args,**kwargs):
        return render(request,'dulqar.html')
    
class VijayView(View):
    def get(self,request,*args,**kwargs):
        return render(request,'vijay.html')
    
class AlluArjunView(View):
    def get(self,request,*args,**kwargs):
        return render(request,'alluarjun.html')


#coursename:DjangoReactFullStack
#backendframework:pythondjango
#frontend:react
#duration:7 month

class CourseDetailsView(View):
    def get(self,request,*args,**kwargs):
        data={
            "course_name":"Django React Full Stack",
            "backendframework":"python django",
            "frontend":"React",
            "duration":"7 months"
        }

        return render(request,'course_details.html',data)