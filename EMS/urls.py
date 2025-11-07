from django.urls import path
from .views import *


urlpatterns=[
    path('home/',myHome),
    path('about/',myAbout),
    path('dtl/',mydtl),
    path('mycalc/',Mycalc),
]