# Sistema de Admisión de Urgencias Hospitalarias
## Caso de Estudio 4 – SENA | POO con Python y Django Rest Framework

**Fechas de Sustentación:** 9, 10 y 11 de diciembre

---

### Requisitos previos
- Python 3.10 o superior
- Visual Studio Code / Visual Studio / PyCharm

---

### Instalación y ejecución (paso a paso)

1. **Abre la carpeta** `admision_urgencias` en Visual Studio Code.

2. **Crea y activa un entorno virtual** (recomendado):

   ```bash
   # En la terminal de VS Code
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Instala las dependencias**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Aplica las migraciones**:

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **(Opcional) Crea un superusuario** para el admin:

   ```bash
   python manage.py createsuperuser
   ```

6. **Ejecuta el servidor**:

   ```bash
   python manage.py runserver
   ```

7. **Prueba el endpoint**:

   - **Browsable API**: http://127.0.0.1:8000/api/admissions/
   - **Admin**: http://127.0.0.1:8000/admin/

---

### Endpoint principal

**POST** `/api/admissions/`

#### Ejemplo de JSON (cópialo en Postman o Thunder Client)

```json
{
  "patient_identification": "CC-1023456789",
  "admission_date": "2026-12-05T21:45:00Z",
  "consultation_reason": "Dolor torácico intenso de inicio súbito con disnea",
  "triage": {
    "level": 2,
    "symptoms_description": "Dolor precordial opresivo irradiado a brazo izquierdo, diaforesis y náuseas. Paciente hemodinámicamente inestable."
  },
  "vital_signs": [
    {
      "blood_pressure": "90/55",
      "temperature": 36.8,
      "heart_rate": 118,
      "oxygen_saturation": 91
    },
    {
      "blood_pressure": "88/52",
      "temperature": 36.9,
      "heart_rate": 122,
      "oxygen_saturation": 89
    }
  ]
}
```

---

### Características implementadas

| Requisito                          | Estado | Cómo se resolvió                                      |
|------------------------------------|--------|-------------------------------------------------------|
| Modelos relacionados               | ✅     | Admission + Triage (1:1) + VitalSign (1:N)            |
| Composición fuerte                 | ✅     | `on_delete=CASCADE` + related_name                    |
| Serializadores anidados escribibles| ✅     | Override de `create()`                                |
| Transacción atómica (rollback)     | ✅     | `@transaction.atomic`                                 |
| Validación mínimo 1 signo vital    | ✅     | `validate_vital_signs`                                |
| Nivel de triaje estricto 1-5       | ✅     | Validators + validación en serializer                 |
| Endpoint único POST                | ✅     | `AdmissionViewSet`                                    |

---

### Estructura del proyecto

```
admision_urgencias/
├── manage.py
├── requirements.txt
├── README.md
├── urgencias/               # Configuración del proyecto
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── admisiones/              # Aplicación principal
    ├── models.py            # Modelos con composición
    ├── serializers.py       # Serializadores anidados + atomic
    ├── views.py
    ├── urls.py
    ├── admin.py
    └── apps.py
```

---

### Tips para la sustentación

1. Explica la diferencia entre **asociación** y **composición fuerte**.
2. Muestra el método `create` con `@transaction.atomic` y explica qué pasa si falla un signo vital.
3. Demuestra en vivo un caso de error (nivel de triaje = 6 o array vacío de signos vitales) y cómo se hace rollback.
4. Muestra el diagrama UML de clases.

¡Éxito en la sustentación! 🚀
```