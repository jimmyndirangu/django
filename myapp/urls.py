from django.urls import path
from myapp import views

urlpatterns=[
   path('',views.home,name='my_home'),
   path('about/',views.aboutus,name='my_about'),
   path('gallery/',views.gallery,name='my_gallery'),
   path('contact/',views.contact,name='my_contact'),
   path('services/',views.services,name='my_services')

]