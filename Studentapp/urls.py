from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
     path('register/', views.userregister, name='register'),
     path('login/',views.userlogin,name='login'),
      path('logout/',views.userlogout,name='logout'),
    path('add',views.addstudent,name="add"),
    path('liststudent',views.liststudent,name="liststudent"),
    path('studentupdate/<int:id>/',views.studentedit,name="studentupdate"),
     path('studentdelete/<int:id>/',views.deletestudent,name="studentdelete")




]