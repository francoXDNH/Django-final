from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


class Admission(models.Model):
    """
    Cabecera de Admisión de Urgencias.
    Contiene la composición fuerte con Triage (1:1) y VitalSign (1:N).
    """
    patient_identification = models.CharField(
        max_length=50,
        verbose_name="Identificación del paciente"
    )
    admission_date = models.DateTimeField(
        default=timezone.now,
        verbose_name="Fecha de ingreso"
    )
    consultation_reason = models.TextField(
        verbose_name="Motivo de consulta"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Admisión de Urgencias"
        verbose_name_plural = "Admisiones de Urgencias"
        ordering = ['-admission_date']

    def __str__(self):
        return f"Admisión {self.id} - {self.patient_identification}"


class Triage(models.Model):
    """
    Clasificación de Triaje (Relación 1 a 1 – Composición fuerte).
    Nivel de gravedad clínica estricto entre 1 y 5.
    """
    admission = models.OneToOneField(
        Admission,
        on_delete=models.CASCADE,
        related_name='triage'
    )
    level = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name="Nivel de triaje (1-5)"
    )
    symptoms_description = models.TextField(
        verbose_name="Descripción detallada de síntomas"
    )

    class Meta:
        verbose_name = "Triaje"
        verbose_name_plural = "Triajes"

    def __str__(self):
        return f"Triaje Nivel {self.level} - Admisión {self.admission_id}"


class VitalSign(models.Model):
    """
    Signos Vitales Iniciales (Relación 1 a Muchos – Composición fuerte).
    Se exige al menos un registro válido en la admisión.
    """
    admission = models.ForeignKey(
        Admission,
        on_delete=models.CASCADE,
        related_name='vital_signs'
    )
    blood_pressure = models.CharField(
        max_length=15,
        verbose_name="Presión arterial (ej: 120/80)"
    )
    temperature = models.DecimalField(
        max_digits=4,
        decimal_places=1,
        verbose_name="Temperatura (°C)"
    )
    heart_rate = models.PositiveIntegerField(
        verbose_name="Frecuencia cardíaca (lpm)"
    )
    oxygen_saturation = models.PositiveIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        verbose_name="Saturación de oxígeno (%)"
    )
    measured_at = models.DateTimeField(
        default=timezone.now,
        verbose_name="Momento de la medición"
    )

    class Meta:
        verbose_name = "Signo Vital"
        verbose_name_plural = "Signos Vitales"
        ordering = ['measured_at']

    def __str__(self):
        return f"SV Admisión {self.admission_id} - FC:{self.heart_rate}"