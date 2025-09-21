from django.contrib import admin
from .models import Doctors

# Register your models here.


class Feature(admin.ModelAdmin):
    list_display = ["Full_name", "Physition_id"]
    list_filter = ["Full_name", "Physition_id"]
    search_fields = ["Full_name", "Physition_id"]


admin.site.register(Doctors, Feature)
