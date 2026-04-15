import csv
import random
from datetime import datetime, timedelta

# --- Datos base (manteniendo el estilo del ejemplo) ---

hc_id_start = 80001000

tipos = ["Ingreso", "Consulta Externa", "Urgencias"]

diagnosticos_oncologicos = [
    "Adenocarcinoma de pulmón - Estadio IIIB", "Carcinoma ductal infiltrante de mama", "Glioblastoma multiforme",
    "Leucemia linfoblástica aguda", "Cáncer de próstata metastásico", "Carcinoma escamoso de cavidad oral",
    "Linfoma de Hodgkin", "Melanoma maligno - Breslow grueso", "Cáncer colorrectal - Metástasis hepáticas",
    "Tumor de ovario", "Carcinoma urotelial de vejiga", "Mieloma múltiple", "Cáncer gástrico difuso",
    "Tumor de células germinales testiculares", "Carcinoma hepatocelular", "Cáncer de páncreas irresecable",
    "Sarcoma de partes blandas", "Tumor neuroendocrino de intestino delgado", "Cáncer de tiroides anaplásico",
    "Leucemia mieloide crónica", "Carcinoma de células renales", "Tumor de Wilms", "Mesotelioma pleural",
    "Cáncer de esófago", "Carcinoma basocelular infiltrante", "Tumor hipofisario funcionante"
]

# Jefes de Servicio (Oncología y relacionados)
jefes = [
    "Dr. A.Salas (Jefe de Oncología Médica)", "Dra. B. Ramos (Jefa de Oncología Radioterápica)",
    "Dr. C. Duarte (Jefe de Hematología)", "Dra. E. Sanz (Jefa de Oncología Quirúrgica)",
    "Dr. F. León (Jefe de Anatomía Patológica)", "Dra. I. Toledo (Jefa de Cuidados Paliativos)"
]

# Equipos médicos (multiplicamos los del ejemplo)
equipos_base = [
    ["Dr. A. Torres", "Dra. E. Vega", "Dr. F. Herrera", "Enf. Isabel Gil"],
    ["Dr. F. Moreno", "Dra. P. Ortiz", "Dr. C. Rubio", "Enf. Teresa Ruiz"],
    ["Dr. J. Ramos", "Dra. M. Gil", "Dr. A. Castro", "Enf. Elena Pastor"],
    ["Dra. B. Molina", "Dr. J. Santana", "Dra. C. Ferrer", "Enf. Raquel Herrera"],
    ["Dr. M. Díaz", "Dra. T. Martín", "Dr. J. Pérez", "Enf. Patricia García"],
    ["Dra. S. Jiménez", "Dr. D. Romero", "Dra. M. Serrano", "Enf. Raquel Mora"],
    ["Dr. L. Gómez", "Dra. C. Ruiz", "Dr. A. León","Enf. J. Mora"],
    ["Dra. N. Fuentes", "Dr. M. León", "Dra. A. Pastor","Enf. J. Sánchez"]
]

paises_ciudades = [
    "España - Barcelona", "España - Madrid", "España - Valencia", "España - Andalucía", "España - Galicia",
    "México - Ciudad de México", "Argentina - Buenos Aires", "Colombia - Bogotá", "Chile - Santiago", "Perú - Lima"
]

ratings = ["Leve", "Leve-Moderado", "Moderado", "Moderado-Grave", "Grave", "Crítico", "Muy Crítico"]

# Especialidades en "listed_in" (siempre incluyendo Oncología)
especialidades_secundarias = [
    "Neumología", "Ginecología", "Neurocirugía", "Hematología", "Urología", "Otorrinolaringología",
    "Digestivo", "Cirugía General", "Cuidados Paliativos", "Radiología Intervencionista",
    "Medicina Interna", "Dermatología", "Oncología Radioterápica", "Hepatología"
]

descripciones_base = [
    "Paciente con antecedentes de {antecedente}. Ingresa por {diagnostico}. Consciente y orientado. Se decide {plan}.",
    "{diagnostico}. Se solicita {prueba} para completar estadiaje. El paciente refiere {sintoma}.",
    "Paciente ingresado por {diagnostico}. Evolución {evolucion}. Pendiente de {pendiente}. Pronóstico {pronostico}.",
    "Primera consulta por {diagnostico}. Se realiza anamnesis y exploración. Se solicita {prueba}.",
    "Revisión periódica de {diagnostico}. Paciente asintomático. Se mantiene tratamiento. Próxima cita en {tiempo} meses.",
    "Paciente acude a urgencias por {sintoma_agudo} relacionado con su diagnóstico de {diagnostico}. Se administra {tratamiento}."
]

antecedentes = ["HTA", "Diabetes tipo 2", "cardiopatía isquémica", "EPOC", "dislipemia", "hepatitis crónica", "sin alergias conocidas", "obesidad"]
planes = ["inicio de quimioterapia", "radioterapia paliativa", "cirugía programada", "tratamiento de soporte", "ingreso para control del dolor"]
pruebas = ["PET-TAC", "biopsia", "analítica completa", "resonancia magnética", "marcadores tumorales"]
sintomas = ["dolor óseo", "astenia", "pérdida de peso", "disnea", "tos irritativa"]
evoluciones = ["favorable", "lenta pero progresiva", "estacionaria", "con complicaciones"]
pendientes = ["resultado de biopsia", "interconsulta a radioterapia", "prueba de imagen", "valoración por comité"]
pronosticos = ["leve", "leve-moderado", "moderado", "grave", "crítico"]
sintomas_agudos = ["dolor torácico", "disnea súbita", "fiebre", "sangrado", "confusión"]
tratamientos_agudos = ["oxigenoterapia", "analgesia intravenosa", "antibioterapia", "transfusión"]
tiempos_revision = ["1", "3", "6"]

# --- Función para generar una fecha aleatoria entre 2020 y 2025 ---
def random_date():
    start_date = datetime(2020, 1, 1)
    end_date = datetime(2025, 12, 31)
    delta = end_date - start_date
    random_days = random.randint(0, delta.days)
    return (start_date + timedelta(days=random_days)).strftime("%Y-%m-%d")

# --- Función para generar una descripción dinámica ---
def generar_descripcion(diagnostico):
    plantilla = random.choice(descripciones_base)
    desc = plantilla.format(
        antecedente=random.choice(antecedentes),
        diagnostico=diagnostico.lower(),
        plan=random.choice(planes),
        prueba=random.choice(pruebas),
        sintoma=random.choice(sintomas),
        evolucion=random.choice(evoluciones),
        pendiente=random.choice(pendientes),
        pronostico=random.choice(pronosticos),
        sintoma_agudo=random.choice(sintomas_agudos),
        tratamiento=random.choice(tratamientos_agudos),
        tiempo=random.choice(tiempos_revision)
    )
    # Capitalizar primera letra
    return desc[0].upper() + desc[1:]

# --- Generación de los 10,000 registros ---
datos = []
for i in range(10000):
    hc_id = hc_id_start + i
    tipo = random.choice(tipos)
    diagnostico = random.choice(diagnosticos_oncologicos)
    
    # 70% de las veces tiene jefe, 30% no (como en el ejemplo)
    if random.random() < 0.7:
        dr = random.choice(jefes)
    else:
        dr = ""
    
    cast_equipo = random.choice(equipos_base)
    cast_str = ", ".join(cast_equipo)
    
    country = random.choice(paises_ciudades)
    date_added = random_date()
    # El release_year será el año de date_added (como en el ejemplo)
    diag_year = int(date_added.split("-")[0])
    
    rating = random.choice(ratings)
    
    # Duración aleatoria entre 1 y 60 días
    duration_days = random.randint(1, 500)
    duration = f"{duration_days} días"
    
    # listed_in siempre incluye Oncología + otra especialidad
    listed_in = f"Oncología, {random.choice(especialidades_secundarias)}"
    
    description = generar_descripcion(diagnostico)
    
    datos.append([
        hc_id, tipo, diagnostico, dr, cast_str, country,
        date_added, diag_year, rating, duration, listed_in, description
    ])

# --- Guardar el archivo CSV ---
archivo_csv = "pacientes_oncologicos.csv"
cabeceras = ["HC_id", "Tipo", "Diag", "Dr Responsable", "Equipo", "País", "Fecha_diag", "Año_diag", "Gravedad", "duration", "Área", "Descripción"]

with open(archivo_csv, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(cabeceras)
    writer.writerows(datos)

print(f"¡Archivo '{archivo_csv}' generado con éxito con {len(datos)} registros!")