from rest_framework import serializers
from django.db import transaction
from .models import Admission, Triage, VitalSign


class VitalSignSerializer(serializers.ModelSerializer):
    class Meta:
        model = VitalSign
        fields = [
            'id',
            'blood_pressure',
            'temperature',
            'heart_rate',
            'oxygen_saturation',
            'measured_at',
        ]
        read_only_fields = ['id']


class TriageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Triage
        fields = [
            'id',
            'level',
            'symptoms_description',
        ]
        read_only_fields = ['id']


class AdmissionSerializer(serializers.ModelSerializer):
    """
    Serializador principal anidado y escribible.
    - Triage: 1 a 1 (composición fuerte)
    - Vital Signs: 1 a Muchos (mínimo 1)
    - Operación atómica con transaction.atomic()
    """
    triage = TriageSerializer()
    vital_signs = VitalSignSerializer(many=True)

    class Meta:
        model = Admission
        fields = [
            'id',
            'patient_identification',
            'admission_date',
            'consultation_reason',
            'triage',
            'vital_signs',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']

    def validate_vital_signs(self, value):
        """Regla de negocio: al menos un signo vital válido."""
        if not value or len(value) == 0:
            raise serializers.ValidationError(
                "Debe registrarse al menos un signo vital inicial."
            )
        return value

    def validate_triage(self, value):
        """Validación adicional del nivel de triaje."""
        level = value.get('level')
        if level is not None and not (1 <= level <= 5):
            raise serializers.ValidationError(
                "El nivel de triaje debe estar estrictamente entre 1 y 5."
            )
        return value

    @transaction.atomic
    def create(self, validated_data):
        """
        Persistencia atómica:
        1. Se extraen los datos anidados.
        2. Se crea la Admisión (padre).
        3. Se crea el Triaje (1:1).
        4. Se crean los Signos Vitales (1:N).
        Si cualquier paso falla → rollback automático de toda la transacción.
        """
        triage_data = validated_data.pop('triage')
        vital_signs_data = validated_data.pop('vital_signs')

        # 1. Crear cabecera de admisión
        admission = Admission.objects.create(**validated_data)

        # 2. Crear triaje (composición 1:1)
        Triage.objects.create(admission=admission, **triage_data)

        # 3. Crear signos vitales (composición 1:N)
        for vs_data in vital_signs_data:
            VitalSign.objects.create(admission=admission, **vs_data)

        return admission