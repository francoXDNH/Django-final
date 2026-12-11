from django.contrib import admin
from .models import Admission, Triage, VitalSign


class VitalSignInline(admin.TabularInline):
    model = VitalSign
    extra = 1


class TriageInline(admin.StackedInline):
    model = Triage
    can_delete = False


@admin.register(Admission)
class AdmissionAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient_identification', 'admission_date', 'consultation_reason')
    search_fields = ('patient_identification', 'consultation_reason')
    list_filter = ('admission_date',)
    inlines = [TriageInline, VitalSignInline]
    date_hierarchy = 'admission_date'


@admin.register(Triage)
class TriageAdmin(admin.ModelAdmin):
    list_display = ('id', 'admission', 'level', 'symptoms_description')
    list_filter = ('level',)


@admin.register(VitalSign)
class VitalSignAdmin(admin.ModelAdmin):
    list_display = ('id', 'admission', 'blood_pressure', 'temperature', 'heart_rate', 'oxygen_saturation')
    list_filter = ('measured_at',)