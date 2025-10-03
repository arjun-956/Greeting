from django.shortcuts import render
from django.views.generic import View


# url:8000/
# method:get
# result:goodmorning ,html

    
class GoodAfternoonView(View):

    def get(self,request,*args,**kwargs):

        return render(request,"good_afternoon.html")
    
# render use to  response html page html temp data okke undengil

# templates is a folder  
# model & viwes are pythonfile


class HelloWorldView(View):
    def get(self,request,*args,**kwargs):

        return render(request,"hello_world.html")
    

# get(10,30,40,n=10,n=23,n=43)
# args=(10,30,40)
# kwargs={'n'=10,'n'=23,'n'=43}

        
class GoodMorningView(View):

    def get(self,request,*args,**kwargs):

        return render(request,"good_morning.html")
    

class SelfIntroView(View):
    
    def get(self,request,*args,**kwargs):
        
        data={"name":"arjun" ,"age":13,"gender":"male","course":"django"}

        return render(request,"intro.html",data)
    
class VehicleDetailView(View):

    def get(self,request,*args,**kwargs):

        data={"ktm":390,
              "model":2001,
              "bike_num":"kl-29-293",
              "price":"1 lack"
             }

        return render(request,"vehicle_intro.html",data)
    

class MobileDetailView(View):

    def get(self,request,*args,**kwargs):

        data={"mobile":"samsung",
              "processor":"snapdragon 8th gen",
              "price":23000,
              "camera":"50 mp",
              "battery":"5000 Mah"
              
             }
        
        return render(request,"mobile.html",data)
    

class HeadPhoneView(View):

    def get(self,request,*args,**kwargs):

        data={
            "headphone":"Boat",
            "price":"1200",
            "blutooth":"wireless",
            "batterry":"1 hour"
        }

        return render(request,"headphone.html",data)


