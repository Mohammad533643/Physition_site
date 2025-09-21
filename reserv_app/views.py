from django.shortcuts import render, redirect
from django.shortcuts import render
from django.views.generic import TemplateView
from .models import Doctors
import json

from .serializers import User_serializer, Doctors_Serializer
from rest_framework import viewsets
from django.contrib.auth import get_user_model

User = get_user_model()


class ManageCreator(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = User_serializer


class Doctor_api(viewsets.ModelViewSet):
    queryset = Doctors.objects.all()
    serializer_class = Doctors_Serializer


class Home(TemplateView):
    template_name = "home.html"


class Reserv(TemplateView):
    template_name = "reserv.html"


class Call(TemplateView):
    template_name = "call_with_us.html"


class About_us(TemplateView):
    template_name = "about_us.html"


def Doctor(request):
    doctor_list = Doctors.objects.all()
    context = {
        'doctors': doctor_list
    }
    return render(request, 'doctors_list.html', context)


def submit_appointment(request):
    status = True
    if request.method == 'POST':
        doctor_id = request.POST.get('id')
        email = request.POST.get('email')
        date = request.POST.get('date')
        time = request.POST.get('time')

        with open("reserv_app/reserv.json", "r") as file1:
            my_data = json.load(file1)
        try:
            for i in my_data:
                for j in i:
                    if (j == doctor_id) and (i[j][0] == date) and (i[j][1] == time):
                        status = False
        except:
            pass

        if status == True:
            with open("reserv_app/reserv.json", "w") as file2:
                info = {doctor_id: [date, time, email]}
                my_data.append(info)
                json.dump(my_data, file2, indent=3)
            message = f"رزرو نوبت شما برای پزشک با کد {doctor_id} در تاریخ {date} و ساعت {time} با موفقیت انجام شد."

            return render(request, 'reserv.html', {'message': message})
        else:
            message = "لطفا کد پزشک، تاریخ و ساعت را به درستی وارد کنید."
            return render(request, 'reserv.html', {'message': message})

    return redirect('your_reserv_url_name')
