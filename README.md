🫀 Myocardium AI

Sistema de predicción temprana de infarto cardíaco basado en Inteligencia Artificial

1. 🧠 Problema que resuelve

El infarto agudo al miocardio es una de las principales causas de muerte a nivel mundial.
En servicios de urgencia, los médicos deben tomar decisiones rápidas basándose en signos vitales y biomarcadores, muchas veces bajo presión de tiempo e incertidumbre.

Myocardium AI aborda este problema utilizando Machine Learning para estimar, a partir de datos clínicos básicos, la probabilidad de que un paciente esté cursando un infarto cardíaco.

El sistema no reemplaza al médico, sino que actúa como una herramienta de apoyo a la decisión clínica.

2. 🧬 Variables del modelo

Cada paciente se describe mediante las siguientes variables clínicas:

Variable	Descripción
Age	Edad del paciente
Gender	Sexo biológico (1 = hombre, 0 = mujer)
Heart rate	Frecuencia cardíaca (latidos por minuto)
Systolic blood pressure	Presión arterial sistólica (mmHg)
Diastolic blood pressure	Presión arterial diastólica (mmHg)
Blood sugar	Glucosa en sangre
CK-MB	Enzima cardíaca indicadora de daño muscular
Troponin	Biomarcador principal de infarto
3. 🎯 Variable objetivo (Target)

El modelo aprende a predecir la variable:

target

Valor	Significado
1	Infarto cardíaco confirmado
0	No infarto

Este valor representa el diagnóstico médico real, basado en pruebas de laboratorio y evaluación clínica.

4. 🧠 Enfoque del modelo

Se entrena un modelo de clasificación (Random Forest) que aprende la relación entre:

signos vitales

biomarcadores

perfil del paciente

y la ocurrencia real de un infarto.

El modelo devuelve una probabilidad clínica:

P(Infarto = 1)

5. 🧩 Arquitectura MVC

La aplicación está diseñada usando el patrón MVC (Model–View–Controller), ampliamente utilizado en sistemas clínicos y financieros por su claridad y seguridad.

¿Qué significa MVC?
Capa	Rol
Model	Contiene la inteligencia: el modelo de IA
View	La interfaz que ve el usuario (HTML)
Controller	La lógica que conecta la vista con el modelo

Esto permite que:

la IA sea estable y auditable

la interfaz pueda cambiar sin afectar el modelo

los datos estén validados antes de usarse

6. 🗂️ Estructura del proyecto
MVC/
 ├── app.py
 ├── controller.py
 ├── model.py
 ├── modelo_infarto_artifact.pkl
 └── templates/
      └── index.html

7. 🧠 model.py — Capa MODEL

Esta capa:

carga el archivo modelo_infarto_artifact.pkl

conoce las variables clínicas esperadas

recibe un paciente y devuelve la probabilidad de infarto

No sabe nada de HTML ni de FastAPI.
Es una librería médica pura.

8. 🧠 controller.py — Capa CONTROLLER

Esta capa:

define el contrato clínico (qué variables deben llegar)

valida que los datos estén completos

convierte strings del formulario en números

llama al modelo

construye una respuesta lista para la API

Es el médico de urgencias que traduce lo que ingresa el usuario en una consulta al modelo.

9. 🧠 app.py — Capa de integración

Este archivo:

levanta el servidor FastAPI

conecta el HTML con el controller

define las rutas / y /predict

Es el hospital que coordina todo.

10. 🧠 index.html — Capa VIEW

Es la interfaz gráfica:

permite ingresar edad, presión, troponina, etc.

envía esos datos al backend

muestra la probabilidad de infarto

No contiene lógica médica ni modelos.

11. 🔄 Flujo completo del sistema (MVC)

El usuario ingresa datos clínicos en index.html

El navegador envía esos datos a /predict

app.py recibe la solicitud

controller.py valida y normaliza los datos

model.py calcula la probabilidad usando el modelo entrenado

El resultado vuelve al controller

Se envía al navegador

El usuario ve el riesgo de infarto

12. 🧠 Conclusión

Myocardium AI es un microservicio clínico basado en Machine Learning, diseñado con arquitectura profesional MVC, capaz de evaluar en tiempo real el riesgo de infarto cardíaco usando biomarcadores y signos vitales.

Es un ejemplo real de cómo la IA puede integrarse de forma segura, clara y escalable en sistemas de apoyo a la medicina moderna.