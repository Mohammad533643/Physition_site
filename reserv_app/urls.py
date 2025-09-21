from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import Home, Reserv, Call, About_us, Doctor, submit_appointment, ManageCreator, Doctor_api

router_1 = DefaultRouter()
router_1.register("", ManageCreator)

router_2 = DefaultRouter()
router_2.register("", Doctor_api)

urlpatterns = [
    path("home/", Home.as_view(), name="home"),
    path("reserv/", Reserv.as_view(), name="reserv"),
    path("call/", Call.as_view(), name="call"),
    path("about/", About_us.as_view(), name="about"),
    path("doctors/", Doctor, name="doctor"),
    path('submit_appointment/', submit_appointment, name='submit_appointment'),
    path('users/', include(router_1.urls), name='users'),
    path('doctor_api/', include(router_2.urls), name='doctor_api'),
]
