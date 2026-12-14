# -*- coding: utf-8 -*-
r"""
Fuente única de datos de gestión del proyecto CyberDOJO.

Genera:
  - comun/datos.tex            -> macros con cifras clave (\BAC, \SPIfinal, ...)
  - comun/tablas/*.tex         -> tablas LaTeX reutilizadas por todos los informes
  - hojas de cálculo .xlsx     -> presupuesto, riesgos, cambios, backlog/tablero, validación
  - tablero CSV importable     -> GitHub Projects / Trello / Jira

Ejecutar:  python comun/generar_datos.py   (desde entrega-trabajo-final/)
Así todos los entregables usan exactamente las mismas cifras (integración PMBOK).
"""
import csv
import os
from datetime import date, timedelta

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMUN = os.path.join(RAIZ, "comun")
TABLAS = os.path.join(COMUN, "tablas")
os.makedirs(TABLAS, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. Equipo
# ---------------------------------------------------------------------------
EQUIPO = {
    "JC": ("Chura Acabana, Julio Rubén", "Director del proyecto / Product Owner"),
    "DH": ("Huamani Ollachica, David Alfredo", "Scrum Master / Líder de Frontend"),
    "MA": ("Alvarez Choque, Miguel Ángel", "Líder de Backend / Arquitecto de software"),
    "EC": ("Cuno Salazar, Eduardo Joel", "Responsable de IA, Riesgos y Cambios"),
    "MR": ("Ramirez Ccahuana, Max Edu", "Responsable de QA, DevOps y Costos"),
}
ORDEN = ["JC", "DH", "MA", "EC", "MR"]

TARIFA = 25.0          # S/ por hora (valor referencial desarrollador junior)
TC = 3.75              # tipo de cambio S/ por USD
FMT = "%d/%m/%Y"


def d(s):
    a, m, dd = s.split("-")
    return date(int(a), int(m), int(dd))


def f(x):
    return x.strftime(FMT)


def esc(s):
    rep = {"&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_"}
    return "".join(rep.get(c, c) for c in str(s))


def soles(x, dec=2):
    s = f"{x:,.{dec}f}"
    return "S/~" + s


# ---------------------------------------------------------------------------
# 2. Sprints: línea base (plan) y ejecución real
# ---------------------------------------------------------------------------
SPRINTS_PLAN = [
    ("S0", "Inicio y planificación", "2026-01-01", "2026-01-06", 30),
    ("S1", "Base: usuarios, onboarding y modelos", "2026-01-07", "2026-01-11", 90),
    ("S2", "Simulación con IA y modo historia", "2026-01-12", "2026-01-18", 100),
    ("S3", "Mascotas 3D, despliegue y quiz", "2026-01-19", "2026-01-25", 90),
    ("S4", "Logros, créditos y control de costos", "2026-01-26", "2026-02-01", 80),
    ("S5", "Pruebas, documentación y release v1.0", "2026-02-02", "2026-02-08", 60),
    ("C", "Cierre académico y sustentación", "2026-12-01", "2026-12-15", 30),
]
# Ejecución real (sprints S6-S8 nacen de la re-planificación aprobada en CR-06)
SPRINTS_REAL = [
    ("S0", "2026-01-01", "2026-01-06", 28),
    ("S1", "2026-01-07", "2026-01-11", 94),
    ("S2", "2026-01-12", "2026-01-18", 102),
    ("S3", "2026-01-19", "2026-01-25", 92),
    ("S4", "2026-01-26", "2026-02-01", 6),
    ("S5", "2026-02-02", "2026-02-08", 4),
    ("S6", "2026-02-09", "2026-02-15", 56),
    ("S7", "2026-02-16", "2026-02-22", 60),
    ("S8", "2026-02-23", "2026-02-27", 46),
    ("C", "2026-12-01", "2026-12-15", 32),
]

# ---------------------------------------------------------------------------
# 3. Product backlog (historias de usuario)
#   id, épica, historia, SP, MoSCoW, sprint plan, responsable, EDT, criterio, fecha real fin, nota
# ---------------------------------------------------------------------------
BACKLOG = [
    ("US01", "E1 Usuarios", "Como niño quiero registrarme e iniciar sesión de forma segura para guardar mi progreso", 8, "Must", "S1", "MA", "1.3.1",
     "Registro/login con JWT (acceso 1 h, refresco 7 d); contraseñas con hash; 401 ante token inválido", "2026-01-10", ""),
    ("US02", "E1 Usuarios", "Como usuario quiero editar mi perfil (avatar, país, preferencias) para personalizar la experiencia", 5, "Should", "S1", "DH", "1.4.1",
     "Perfil editable con avatar en Cloudinary y lista de países; cambios persisten en backend", "2026-01-14", "Dependía del endpoint de países (US02 se cerró en S2)"),
    ("US03", "E2 Onboarding", "Como padre/docente quiero un cuestionario inicial que estime el nivel de riesgo del niño", 8, "Must", "S1", "DH", "1.3.2",
     "Preguntas cerradas y abiertas; cálculo de nivel de riesgo por pesos; asignación de mascota inicial", "2026-01-12", "Integración front-back terminó 1 día tarde"),
    ("US04", "E3 Progresión", "Como jugador quiero ganar XP, niveles y cybercreds para sentir avance", 5, "Must", "S1", "MA", "1.3.3",
     "Modelos de nivel, XP, transacciones de créditos; API REST documentada", "2026-01-11", ""),
    ("US05", "E3 Progresión", "Como jugador quiero tener una mascota virtual que me acompañe", 5, "Should", "S1", "MR", "1.3.3",
     "Modelos Pet, PetState y UserPet; imágenes en Cloudinary", "2026-01-11", ""),
    ("US06", "E4 Minijuegos", "Como jugador quiero minijuegos cortos (swipe) para reforzar conceptos", 5, "Could", "S1", "MR", "1.3.4",
     "Modelos y endpoints de minijuego, sesiones y respuestas", "2026-01-11", ""),
    ("US07", "E5 Simulación IA", "Como sistema necesito un servicio LLM que interprete al antagonista de cada escenario", 8, "Must", "S2", "EC", "1.5.1",
     "Servicio LLM con prompt por escenario, timeout controlado y respuesta JSON {reply, analysis}", "2026-01-13", "Cambio de proveedor aprobado en CR-01"),
    ("US08", "E5 Simulación IA", "Como niño quiero chatear con un antagonista simulado y practicar cómo resistir", 13, "Must", "S2", "EC", "1.5.2",
     "Inicio, chat y reanudación de sesión; historial persistido; 3 intentos del antagonista", "2026-01-17", ""),
    ("US09", "E6 Experiencia", "Como niño quiero un dashboard y un mapa de 6 islas (modo historia) para elegir escenarios", 8, "Must", "S2", "DH", "1.4.3",
     "6 islas enlazadas a escenarios reales; navegación protegida por autenticación", "2026-01-17", ""),
    ("US10", "E3 Progresión", "Como jugador quiero una tienda y una sección de retos para usar mis créditos", 8, "Should", "S2", "DH", "1.4.5",
     "Compra descuenta cybercreds; inventario y equipamiento persistidos", "2026-01-16", ""),
    ("US11", "E5 Simulación IA", "Como sistema debo detectar datos sensibles (regex + IA) y descontar vidas", 8, "Must", "S2", "EC", "1.5.3",
     "Patrones sensibles (teléfono, correo, contraseña, dirección); 3 vidas; resultado ganado/perdido correcto", "2026-02-18", "Lógica de vidas con defectos; corregida en S7 (AC-04)"),
    ("US12", "E3 Progresión", "Como niño quiero ver e interactuar con mi mascota en 3D y equiparla", 8, "Should", "S3", "DH", "1.4.5",
     "Visor 3D (three.js) global; compra y equipamiento; mascota por defecto al registrarse", "2026-01-19", ""),
    ("US13", "E7 Operación", "Como equipo necesitamos la aplicación desplegada en producción", 8, "Must", "S3", "MR", "1.6.2",
     "Frontend en Vercel, backend + PostgreSQL en Railway, HTTPS, CORS/CSRF configurados", "2026-01-20", "Cambio de hosting aprobado en CR-04"),
    ("US14", "E8 Quiz", "Como niño quiero responder quizzes por edad y categoría de riesgo (RF-03)", 13, "Must", "S3", "JC", "1.3.6",
     "Quizzes por segmento de edad; pistas; retroalimentación; monedas suman a cybercreds", "2026-02-13", "Re-planificado en CR-06"),
    ("US15", "E9 Logros", "Como jugador quiero desbloquear logros automáticamente y reclamar recompensas", 8, "Should", "S4", "MA", "1.3.7",
     "Logros por quiz, simulación y compras; notificación toast; reclamo de recompensa", "2026-02-22", "Re-planificado en CR-06"),
    ("US16", "E7 Operación", "Como negocio necesito limitar mensajes por partida para controlar el costo del LLM", 5, "Must", "S4", "EC", "1.5.4",
     "Máx. 10 mensajes de usuario y 3 intentos por partida aplicados en el backend", "2026-02-23", "Formalizado como CR-07"),
    ("US17", "E3 Progresión", "Como jugador quiero recibir créditos y puntaje al ganar un nivel", 5, "Must", "S4", "JC", "1.3.3",
     "Puntos con multiplicador por dificultad; créditos acreditados una sola vez por sesión", "2026-02-18", ""),
    ("US18", "E10 Calidad", "Como equipo necesitamos pruebas automatizadas del backend", 8, "Must", "S5", "MR", "1.6.1",
     "Pruebas de chat, flujo LLM y quiz ejecutables con manage.py test", "2026-02-25", ""),
    ("US19", "E10 Calidad", "Como desarrollador quiero documentación técnica, README y API Swagger", 5, "Must", "S5", "MA", "1.6.3",
     "README con instalación; Swagger en /swagger/; documento de integración", "2026-02-27", ""),
    ("US20", "E6 Experiencia", "Como niño quiero una interfaz legible con transiciones y un tutorial guiado", 5, "Should", "S5", "DH", "1.4.6",
     "Tipografía en rem, transiciones de ruta, tour guiado accesible desde el dashboard", "2026-02-25", ""),
    ("US21", "E6 Experiencia", "Como niño quiero música, efectos y voz (TTS) de mi mascota", 8, "Could", "S3", "JC", "1.4.6",
     "Controles de volumen persistidos; TTS de mascota; sonidos en quiz y tienda", "2026-01-20", "Alcance agregado por CR-05"),
]
BASE_IDS = [b[0] for b in BACKLOG if b[0] != "US21"]
SP_BASE = sum(b[3] for b in BACKLOG if b[0] in BASE_IDS)
SP_TOTAL = sum(b[3] for b in BACKLOG)


def sprint_de_fecha(fecha):
    for sid, ini, fin, _ in SPRINTS_REAL:
        if d(ini) <= fecha <= d(fin):
            return sid
    return "?"


def fin_plan(sid):
    for s in SPRINTS_PLAN:
        if s[0] == sid:
            return d(s[3])


# ---------------------------------------------------------------------------
# 4. EDT / WBS con horas y costos planificados
# ---------------------------------------------------------------------------
EDT = [
    ("1", "CyberDOJO — Plataforma gamificada de ciberseguridad infantil", None, 0),
    ("1.1", "Gestión del proyecto", "JC", 70),
    ("1.1.1", "Inicio: acta, interesados, caso de negocio y validación", "JC", 18),
    ("1.1.2", "Planificación: alcance, cronograma, costos, riesgos, RACI", "DH", 22),
    ("1.1.3", "Seguimiento y control: tablero, informes, cambios, riesgos", "EC", 20),
    ("1.1.4", "Cierre: aceptación, informe de cierre, lecciones", "MR", 10),
    ("1.2", "Análisis y diseño", "MA", 45),
    ("1.2.1", "Requisitos y criterios de aceptación", "JC", 10),
    ("1.2.2", "Arquitectura de software (SPA + API REST + LLM)", "MA", 12),
    ("1.2.3", "Modelo de datos (7 apps Django)", "MA", 13),
    ("1.2.4", "Diseño UX/UI infantil", "DH", 10),
    ("1.3", "Backend (Django REST Framework)", "MA", 120),
    ("1.3.1", "Autenticación y usuarios (JWT)", "MA", 18),
    ("1.3.2", "Onboarding y perfil de riesgo", "MA", 16),
    ("1.3.3", "Progresión, tienda, créditos y mascotas", "MA", 24),
    ("1.3.4", "Minijuegos", "MR", 10),
    ("1.3.5", "Simulación: escenarios, sesiones y mensajes", "EC", 20),
    ("1.3.6", "Quiz educativo RF-03", "JC", 20),
    ("1.3.7", "Logros", "MA", 12),
    ("1.4", "Frontend (Vue 3 + TypeScript)", "DH", 125),
    ("1.4.1", "Base, registro, login y perfil", "DH", 18),
    ("1.4.2", "Onboarding UI", "DH", 14),
    ("1.4.3", "Dashboard y modo historia (6 islas)", "DH", 20),
    ("1.4.4", "Chat de simulación", "EC", 18),
    ("1.4.5", "Tienda, retos y mascota 3D", "DH", 22),
    ("1.4.6", "Audio, TTS, tour guiado y estilos", "DH", 13),
    ("1.4.7", "Quiz UI", "JC", 12),
    ("1.4.8", "Logros UI", "MA", 8),
    ("1.5", "Integración de IA conversacional", "EC", 50),
    ("1.5.1", "Servicio LLM (OpenRouter)", "EC", 14),
    ("1.5.2", "Prompts y 6 escenarios de ingeniería social", "EC", 14),
    ("1.5.3", "Detección de datos sensibles y vidas", "EC", 12),
    ("1.5.4", "Límites de uso y control de costo por partida", "EC", 10),
    ("1.6", "Calidad, despliegue y documentación", "MR", 45),
    ("1.6.1", "Pruebas automatizadas y manuales", "MR", 18),
    ("1.6.2", "Despliegue (Vercel, Railway, PostgreSQL, Cloudinary)", "MR", 15),
    ("1.6.3", "Documentación técnica y de usuario", "MA", 12),
    ("1.7", "Artículo y sustentación", "MA", 25),
    ("1.7.1", "Propuesta de artículo", "MA", 15),
    ("1.7.2", "Diapositivas y guion de sustentación", "DH", 10),
]
HORAS_PLAN = sum(e[3] for e in EDT if e[0].count(".") == 1)
assert HORAS_PLAN == sum(s[4] for s in SPRINTS_PLAN), (HORAS_PLAN, sum(s[4] for s in SPRINTS_PLAN))
for padre in [e for e in EDT if e[0].count(".") == 1]:
    hijos = sum(e[3] for e in EDT if e[0].startswith(padre[0] + ".") and e[0].count(".") == 2)
    assert hijos == padre[3], (padre, hijos)

# Horas por integrante (plan = 96 c/u)
HORAS_MIEMBRO_PLAN = {k: 96 for k in ORDEN}
HORAS_MIEMBRO_REAL = {"JC": 108, "DH": 116, "MA": 100, "EC": 100, "MR": 96}
HORAS_REAL = sum(s[3] for s in SPRINTS_REAL)
assert HORAS_REAL == sum(HORAS_MIEMBRO_REAL.values()), (HORAS_REAL, sum(HORAS_MIEMBRO_REAL.values()))

# ---------------------------------------------------------------------------
# 5. Presupuesto (línea base de costos)
# ---------------------------------------------------------------------------
NO_LABORAL = [
    # concepto, categoría, cantidad, unidad, costo unitario S/, real S/
    ("Railway (backend + PostgreSQL), USD 5/mes x 3 meses", "Infraestructura", 3, "mes", 5 * TC, 2 * 5 * TC),
    ("Vercel (frontend, CDN) — plan gratuito", "Infraestructura", 3, "mes", 0.0, 0.0),
    ("Cloudinary (media) — plan gratuito", "Infraestructura", 3, "mes", 0.0, 0.0),
    ("Créditos OpenRouter (LLM) USD 10", "Servicios de IA", 1, "global", 10 * TC, 6.40 * TC),
    ("GitHub, VS Code, Figma (licencias gratuitas)", "Herramientas", 1, "global", 0.0, 0.0),
    ("Depreciación de 5 laptops (S/ 3 000, 36 meses) x 2 meses", "Equipamiento", 10, "laptop-mes", 3000 / 36, 10 * 3000 / 36),
    ("Internet y energía (5 integrantes x 2 meses)", "Servicios", 10, "persona-mes", 60.0, 600.0),
    ("Validación con usuarios (impresiones, movilidad)", "Validación", 1, "global", 150.0, 90.0),
]
COSTO_LABORAL_PLAN = HORAS_PLAN * TARIFA
COSTO_NOLAB_PLAN = sum(c[2] * c[4] for c in NO_LABORAL)
BAC = COSTO_LABORAL_PLAN + COSTO_NOLAB_PLAN
RESERVA_CONT = round(BAC * 0.10, 2)
LINEA_BASE = BAC + RESERVA_CONT
RESERVA_GEST = round(BAC * 0.05, 2)
PRESUPUESTO_TOTAL = LINEA_BASE + RESERVA_GEST
COSTO_LABORAL_REAL = HORAS_REAL * TARIFA
COSTO_NOLAB_REAL = sum(c[5] for c in NO_LABORAL)
AC_TOTAL = COSTO_LABORAL_REAL + COSTO_NOLAB_REAL
# Costo de US21 (CR-05) financiado con reserva de contingencia
HORAS_CIERRE_PLAN = [x for x in SPRINTS_PLAN if x[0] == "C"][0][4]
COSTO_CIERRE_PLAN = HORAS_CIERRE_PLAN * TARIFA
BAC_MVP = BAC - COSTO_CIERRE_PLAN
# Presupuesto distribuido en el tiempo (curva S): horas del sprint + no laboral prorrateado por días
DIAS_MVP = (d("2026-02-08") - d("2026-01-01")).days + 1
PRES_SPRINT = {}
for _s in SPRINTS_PLAN:
    _lab = _s[4] * TARIFA
    _nl = 0 if _s[0] == "C" else COSTO_NOLAB_PLAN * ((d(_s[3]) - d(_s[2])).days + 1) / DIAS_MVP
    PRES_SPRINT[_s[0]] = _lab + _nl
B_S0 = PRES_SPRINT["S0"]
VALOR_SP = (BAC_MVP - B_S0) / SP_BASE
COSTO_CR05 = 8 * VALOR_SP

# ---------------------------------------------------------------------------
# 6. Curvas plan vs real (SP) y EVM
# ---------------------------------------------------------------------------
cortes = [  # fecha de corte, etiqueta
    ("2026-01-06", "S0"), ("2026-01-11", "S1"), ("2026-01-18", "S2"), ("2026-01-25", "S3"),
    ("2026-02-01", "S4"), ("2026-02-08", "S5"), ("2026-02-15", "S6"), ("2026-02-22", "S7"), ("2026-02-27", "S8"), ("2026-12-15", "C"),
]


def sp_plan_a(fecha):
    tot = 0
    for b in BACKLOG:
        if b[0] in BASE_IDS and fin_plan(b[5]) <= fecha:
            tot += b[3]
    return tot


def sp_real_a(fecha, incluir_cambios=False):
    tot = 0
    for b in BACKLOG:
        if (b[0] in BASE_IDS or incluir_cambios) and d(b[9]) <= fecha:
            tot += b[3]
    return tot


# costo real acumulado por corte (horas reales acumuladas + no laboral prorrateado)
def ac_a(fecha):
    horas = sum(s[3] for s in SPRINTS_REAL if d(s[2]) <= fecha)
    dias_proy = (d("2026-02-27") - d("2026-01-01")).days + 1
    trans = min((fecha - d("2026-01-01")).days + 1, dias_proy)
    nolab = COSTO_NOLAB_REAL * trans / dias_proy
    return horas * TARIFA + nolab


EVM = []
for fc, et in cortes:
    fe = d(fc)
    pv_sp = sp_plan_a(fe)
    ev_sp = sp_real_a(fe)
    pv = sum(PRES_SPRINT[x[0]] for x in SPRINTS_PLAN if d(x[3]) <= fe)
    ev = (B_S0 if fe >= d("2026-01-06") else 0) + ev_sp * VALOR_SP + (PRES_SPRINT["C"] if fe >= d("2026-12-15") else 0)
    ac = ac_a(fe)
    spi = ev / pv if pv else None
    cpi = ev / ac if ac else None
    EVM.append(dict(fecha=fe, et=et, pv_sp=pv_sp, ev_sp=ev_sp, pv=pv, ev=ev, ac=ac, spi=spi, cpi=cpi,
                    sv=ev - pv, cv=ev - ac, real_total=sp_real_a(fe, True)))
FINAL = EVM[-1]
EAC = BAC / FINAL["cpi"]
DIAS_RETRASO = (d("2026-02-27") - d("2026-02-08")).days

# ---------------------------------------------------------------------------
# 7. Riesgos
#   id, riesgo (causa-evento-efecto), categoría, P(1-5), I(1-5), estrategia, respuesta, dueño, disparador,
#   estado final, P_res, I_res, materializado, seguimiento
# ---------------------------------------------------------------------------
RIESGOS = [
    ("R01", "La latencia del LLM supera el timeout del entorno serverless y el chat no responde", "Técnico", 4, 4, "Mitigar",
     "Timeout controlado en backend (30 s), respuesta de contingencia, evaluar mover el servicio LLM a Railway", "EC",
     "Errores 504 en /chat/", "Materializado – mitigado", 2, 3, True,
     "504 Gateway Timeout observado con Gemini 2.5 en Vercel; se aplicó timeout y modelo rápido (Seed 1.6 Flash) por defecto"),
    ("R02", "El costo de la API del LLM excede el presupuesto por uso intensivo de partidas", "Costo", 3, 4, "Mitigar",
     "Proveedor agregador (OpenRouter), modelo económico por defecto, límite de mensajes por partida", "EC",
     "Gasto > USD 5 en una semana", "Cerrado", 1, 3, False,
     "CR-01 y CR-07 aplicados; gasto real USD 6.40 frente a USD 10 planificados"),
    ("R03", "La IA genera contenido inapropiado para menores de 6–12 años", "Ética/legal", 3, 5, "Mitigar",
     "Prompts restringidos por escenario, filtro de patrones, revisión manual de los 6 escenarios", "EC",
     "Reporte de contenido inadecuado", "Activo – monitoreado", 2, 5, False,
     "Sin incidentes en pruebas; se mantiene como riesgo residual de operación"),
    ("R04", "Fallas de despliegue por dependencias y configuración (Pillow, CORS, CSRF, URLs)", "Técnico", 4, 3, "Mitigar",
     "Checklist de despliegue, variables de entorno por ambiente, despliegue temprano en S3", "MR",
     "Build fallido o error de CORS en producción", "Materializado – cerrado", 2, 2, True,
     "Ocurrió el 20/01 y el 24/02; corregido el mismo día (AC-02, AC-06)"),
    ("R05", "Baja disponibilidad del equipo por carga académica y periodo vacacional", "Organiza\\-cional", 3, 4, "Aceptar (activo)",
     "Reserva de contingencia, buffer en S5, re-planificación formal si SPI < 0.8", "JC",
     "Sprint con < 30 % de horas planificadas", "Materializado – cerrado", 2, 3, True,
     "Pausa del 21/01 al 09/02 (S4 y S5 con 10 h); se aprobó CR-06 de re-planificación"),
    ("R06", "Exposición de datos personales de menores (Ley N.° 29733)", "Ética/legal", 2, 5, "Evitar",
     "Minimizar datos (alias, edad, país), HTTPS, JWT, no solicitar datos reales en la simulación", "MA",
     "Dato real detectado en mensajes", "Activo – monitoreado", 1, 5, False,
     "Los patrones sensibles bloquean y advierten; no se almacena nombre real"),
    ("R07", "Secretos o credenciales expuestos en el repositorio o documentación", "Seguridad", 3, 4, "Mitigar",
     "Uso de .env, variables en Railway/Vercel, revisión de PR antes de merge", "MR",
     "Clave visible en un archivo versionado", "Materializado – acción en curso", 2, 4, True,
     "Se detectaron credenciales de Cloudinary en un documento; acción AC-08: rotar claves y depurar"),
    ("R08", "Contratos de API inconsistentes entre frontend y backend", "Técnico", 3, 3, "Mitigar",
     "Swagger (drf-yasg) como contrato, DTOs tipados en TypeScript", "MA",
     "Errores de mapeo de campos en el frontend", "Materializado – cerrado", 1, 2, True,
     "Corrección de DTOs de mascotas y tienda el 19/01 (AC-03)"),
    ("R09", "Baja adopción o interés de los niños en la plataforma", "Negocio", 3, 4, "Mitigar",
     "Gamificación (mascotas, logros, tienda), audio y tour guiado, validación con usuarios", "JC",
     "Sesiones promedio < 5 min en pruebas", "Activo – monitoreado", 2, 4, False,
     "CR-05 añadió audio/TTS; validación de campo pendiente de ampliar"),
    ("R10", "Dependencia de proveedores externos (OpenRouter, Railway, Cloudinary)", "Externo", 2, 4, "Transferir / Mitigar",
     "Configuración alternativa de despliegue (Render), abstracción del cliente LLM", "MR",
     "Caída o cambio de precio del proveedor", "Mitigado", 1, 3, False,
     "CR-08: render.yaml como plan de contingencia"),
    ("R11", "Crecimiento no controlado del alcance (scope creep)", "Gestión", 4, 3, "Mitigar",
     "Comité de control de cambios (CCB), backlog priorizado MoSCoW", "JC",
     "Historias nuevas sin CR", "Mitigado", 2, 2, False,
     "10 solicitudes evaluadas: 8 aprobadas, 1 diferida, 1 rechazada"),
    ("R12", "Cobertura de pruebas insuficiente que deja pasar defectos a producción", "Calidad", 4, 3, "Mitigar",
     "Pruebas automatizadas de chat/LLM/quiz, pruebas manuales por escenario antes de release", "MR",
     "Defecto crítico detectado en producción", "Materializado – mitigado", 2, 3, True,
     "Defectos en lógica de vidas/créditos (18/02) y logros (27/02) corregidos (AC-04, AC-07)"),
]

# ---------------------------------------------------------------------------
# 8. Registro de control de cambios
#  id, fecha, solicitante, descripción, justificación, impacto alcance, tiempo, costo, decisión, fecha decisión, línea base afectada
# ---------------------------------------------------------------------------
CAMBIOS = [
    ("CR-01", "2026-01-13", "EC", "Reemplazar OpenAI gpt-4o-mini por OpenRouter (Bytedance Seed 1.6 Flash y Gemini 2.5 Flash)",
     "Reducir costo por partida y contar con modelos de respaldo", "Sin cambio de SP", "0 días", "-S/ 15 (ahorro estimado)", "Aprobado", "2026-01-13", "Costos"),
    ("CR-02", "2026-01-11", "MA", "Eliminar la app slang\\_engine e integrar la jerga en Preferencias del usuario",
     "Simplificar la arquitectura y evitar una app con un solo modelo", "-3 SP (historia retirada)", "-1 día", "-S/ 280", "Aprobado", "2026-01-11", "Alcance"),
    ("CR-03", "2026-01-15", "MA", "Mover la tienda de mascotas al módulo de progresión (/progression/shop/)",
     "Unificar economía de cybercreds en un solo módulo", "Sin cambio de SP", "0 días", "S/ 0", "Aprobado", "2026-01-15", "Alcance (EDT 1.3.3)"),
    ("CR-04", "2026-01-17", "MR", "Migrar el backend de PythonAnywhere a Railway (PostgreSQL) y el frontend a Vercel",
     "El proxy de PythonAnywhere bloqueaba Cloudinary y el LLM", "Sin cambio de SP", "+1 día", "+S/ 56.25 (Railway)", "Aprobado", "2026-01-18", "Costos, cronograma"),
    ("CR-05", "2026-01-19", "JC", "Agregar música, efectos, TTS de mascota y tour guiado (US21)",
     "Aumentar la motivación y retención de niños (riesgo R09)", "+8 SP", "+2 días (absorbidos)", "+S/ " + f"{COSTO_CR05:,.2f}" + " (reserva de contingencia)", "Aprobado", "2026-01-19", "Alcance, costos"),
    ("CR-06", "2026-02-09", "DH", "Re-planificar quiz RF-03, logros, límites y pruebas en sprints S6–S8; release v1.0 al 27/02",
     "SPI = " + "{:.2f}".format(EVM[5]["spi"]) + " tras pausa del equipo (R05)", "Sin cambio de SP", f"+{DIAS_RETRASO} días", "+S/ 0 (horas re-asignadas)", "Aprobado", "2026-02-09", "Cronograma"),
    ("CR-07", "2026-02-20", "EC", "Limitar a 10 mensajes de usuario y 3 intentos del antagonista por partida",
     "Controlar el costo del LLM y evitar abuso (R02)", "Precisa US16", "0 días", "-30 % costo LLM por partida", "Aprobado", "2026-02-20", "Alcance (criterios)"),
    ("CR-08", "2026-12-10", "MR", "Agregar configuración de despliegue alternativo en Render (render.yaml)",
     "Plan de contingencia ante dependencia de Railway (R10)", "+1 tarea técnica", "0 días", "S/ 0 (plan gratuito)", "Aprobado", "2026-12-10", "Riesgos"),
    ("CR-09", "2026-01-24", "JC", "Panel para padres con reportes de progreso",
     "Pedido de interesados (padres/docentes)", "+21 SP", "+2 semanas", "+S/ 1 970", "Diferido a Fase 2", "2026-01-24", "Ninguna"),
    ("CR-10", "2026-02-16", "MR", "Integrar pasarela de pagos para el plan Pro",
     "Monetización temprana", "+13 SP", "+1 semana", "+S/ 1 220", "Rechazado (fuera del alcance académico)", "2026-02-16", "Ninguna"),
]

# ---------------------------------------------------------------------------
# 9. Acciones correctivas / preventivas
# ---------------------------------------------------------------------------
ACCIONES = [
    ("AC-01", "2026-01-11", "Preventiva", "SPI de S1 = {:.2f}: historias de integración (US02, US03) se arrastran a S2".format(EVM[1]["spi"]),
     "Reunión de re-priorización; integración front-back se planifica por par (frontend + backend)", "DH", "2026-01-12", "SPI S2 = {:.2f}".format(EVM[2]["spi"])),
    ("AC-02", "2026-01-20", "Correctiva", "Build fallido en Railway por Pillow y errores de CORS/HTTPS",
     "Fijar versión de Pillow, configurar CORS/CSRF por ambiente, checklist de despliegue", "MR", "2026-01-20", "Producción estable el mismo día"),
    ("AC-03", "2026-01-19", "Correctiva", "Campos de respuesta incorrectos en DTOs de mascotas/tienda",
     "Alinear DTOs TypeScript con Swagger; revisión cruzada de contratos", "MA", "2026-01-19", "0 errores de mapeo posteriores"),
    ("AC-04", "2026-02-18", "Correctiva", "Lógica de vidas, puntaje y créditos inconsistente al terminar niveles",
     "Refactor de la evaluación de fin de juego; créditos una sola vez por sesión", "EC", "2026-02-18", "US11 y US17 aceptadas"),
    ("AC-05", "2026-02-09", "Correctiva", "Pausa de 19 días (S4–S5) con SPI acumulado {:.2f}".format(EVM[5]["spi"]),
     "CR-06: re-planificación en 3 sprints, aumento temporal de dedicación (aprox. 13 h/persona/semana)", "JC", "2026-02-09", "SPI de recuperación = 1.00 (S6–S8)"),
    ("AC-06", "2026-02-24", "Correctiva", "URL base del API apuntaba a entorno local en producción",
     "Configuración centralizada (api.config.ts) y variable VITE\\_API\\_BASE\\_URL", "MR", "2026-02-24", "Despliegue corregido"),
    ("AC-07", "2026-02-27", "Correctiva", "Conflicto entre lógica de ganar/perder y logros",
     "Prueba de regresión del flujo de fin de partida", "EC", "2026-02-27", "Release v1.0 sin defectos abiertos críticos"),
    ("AC-08", "2026-12-13", "Correctiva", "Credenciales de Cloudinary visibles en documentación del repositorio (R07)",
     "Rotar claves, reemplazarlas por marcadores y revisar historial", "MR", "2026-12-15", "Pendiente de verificación"),
    ("AC-09", "2026-01-24", "Preventiva", "Riesgo de scope creep por solicitudes de interesados (R11)",
     "Toda nueva funcionalidad pasa por CCB con análisis de impacto", "JC", "2026-01-24", "CR-09 diferido, CR-10 rechazado"),
]

# ---------------------------------------------------------------------------
# 10. Tareas de gestión (tablero)
# ---------------------------------------------------------------------------
TAREAS_GESTION = [
    ("G01", "Acta de constitución y caso de negocio", "JC", "S0", "2026-01-06", "1.1.1"),
    ("G02", "Registro de interesados", "JC", "S0", "2026-01-06", "1.1.1"),
    ("G03", "Instrumentos de validación de usuarios", "JC", "S1", "2026-01-10", "1.1.1"),
    ("G04", "Estudio de viabilidad", "JC", "S1", "2026-01-11", "1.1.1"),
    ("G05", "Enunciado de alcance, EDT y product backlog", "MA", "S0", "2026-01-06", "1.1.2"),
    ("G06", "Cronograma y plan de sprints", "DH", "S0", "2026-01-06", "1.1.2"),
    ("G07", "Plan de recursos y matriz RACI", "DH", "S0", "2026-01-06", "1.1.2"),
    ("G08", "Presupuesto y línea base de costos", "MR", "S0", "2026-01-06", "1.1.2"),
    ("G09", "Plan y matriz de riesgos", "EC", "S0", "2026-01-06", "1.1.2"),
    ("G10", "Configuración y mantenimiento del tablero", "DH", "S0", "2026-02-27", "1.1.3"),
    ("G11", "Informes de avance plan vs. real", "DH", "S1", "2026-02-27", "1.1.3"),
    ("G12", "Comité de control de cambios", "EC", "S1", "2026-12-10", "1.1.3"),
    ("G13", "Seguimiento de riesgos y acciones correctivas", "EC", "S1", "2026-12-13", "1.1.3"),
    ("G14", "Control de costos (EVM)", "MR", "S1", "2026-02-27", "1.1.3"),
    ("G15", "Documentación técnica y de usuario", "MA", "S5", "2026-12-12", "1.6.3"),
    ("G16", "Acta de aceptación de entregables", "JC", "C", "2026-12-14", "1.1.4"),
    ("G17", "Informe de cierre y lecciones aprendidas", "MR", "C", "2026-12-14", "1.1.4"),
    ("G18", "Propuesta de artículo", "MA", "C", "2026-12-14", "1.7.1"),
    ("G19", "Diapositivas y guion de sustentación", "DH", "C", "2026-12-15", "1.7.2"),
]

# ===========================================================================
#                      ESCRITURA DE MACROS Y TABLAS LaTeX
# ===========================================================================

def w(nombre, contenido):
    with open(os.path.join(TABLAS, nombre), "w", encoding="utf-8") as fh:
        fh.write("% Archivo generado por comun/generar_datos.py — no editar a mano\n" + contenido)


def num(x, dec=2):
    return f"{x:,.{dec}f}"


macros = {
    "BAC": soles(BAC), "LineaBase": soles(LINEA_BASE), "ReservaCont": soles(RESERVA_CONT),
    "ReservaGest": soles(RESERVA_GEST), "PresupuestoTotal": soles(PRESUPUESTO_TOTAL),
    "CostoLabPlan": soles(COSTO_LABORAL_PLAN), "CostoNoLabPlan": soles(COSTO_NOLAB_PLAN),
    "CostoLabReal": soles(COSTO_LABORAL_REAL), "CostoNoLabReal": soles(COSTO_NOLAB_REAL),
    "ACtotal": soles(AC_TOTAL), "EfectivoPlan": soles(56.25 + 37.5 + 150), "EfectivoReal": soles(2 * 5 * TC + 6.40 * TC + 90), "DesvLab": "{:+.1f}\\,\\%".format((COSTO_LABORAL_REAL / COSTO_LABORAL_PLAN - 1) * 100), "DesvNoLab": "{:+.1f}\\,\\%".format((COSTO_NOLAB_REAL / COSTO_NOLAB_PLAN - 1) * 100), "DifCPI": "{:+.2f}".format(FINAL["cpi"] - 1), "EAC": soles(EAC), "VAC": soles(BAC - AC_TOTAL),
    "HorasPlan": str(HORAS_PLAN), "HorasReal": str(HORAS_REAL),
    "DesvHoras": "{:+.1f}\\,\\%".format((HORAS_REAL / HORAS_PLAN - 1) * 100),
    "DesvCosto": "{:+.1f}\\,\\%".format((AC_TOTAL / BAC - 1) * 100),
    "Tarifa": soles(TARIFA), "TC": f"{TC:.2f}",
    "SPbase": str(SP_BASE), "SPtotal": str(SP_TOTAL), "ValorSP": soles(VALOR_SP),
    "SPIsCinco": f"{EVM[5]['spi']:.2f}", "SPIsUno": f"{EVM[1]['spi']:.2f}", "SPIsDos": f"{EVM[2]['spi']:.2f}",
    "SPIsTres": f"{EVM[3]['spi']:.2f}", "SPIsCuatro": f"{EVM[4]['spi']:.2f}",
    "SPIsSeis": f"{EVM[6]['spi']:.2f}", "CPIsSeis": f"{EVM[6]['cpi']:.2f}", "CPIsSiete": f"{EVM[7]['cpi']:.2f}", "CPIsCuatro": f"{EVM[4]['cpi']:.2f}", "CPIsCero": f"{EVM[0]['cpi']:.2f}", "SPIsSiete": f"{EVM[7]['spi']:.2f}",
    "SPIfinal": f"{FINAL['spi']:.2f}", "SPIsOcho": f"{EVM[8]['spi']:.2f}", "CPIsOcho": f"{EVM[8]['cpi']:.2f}", "BACmvp": soles(BAC_MVP), "CPIfinal": f"{FINAL['cpi']:.2f}",
    "CPIsCinco": f"{EVM[5]['cpi']:.2f}", "CPIsUno": f"{EVM[1]['cpi']:.2f}", "CPIsDos": f"{EVM[2]['cpi']:.2f}", "CPIsTres": f"{EVM[3]['cpi']:.2f}",
    "DiasRetraso": str(DIAS_RETRASO), "CostoCRcinco": soles(COSTO_CR05),
    "NumRiesgos": str(len(RIESGOS)), "NumRiesgosMat": str(sum(1 for r in RIESGOS if r[12])),
    "NumCambios": str(len(CAMBIOS)), "NumCambiosAprob": str(sum(1 for c in CAMBIOS if c[8] == "Aprobado")),
    "NumAcciones": str(len(ACCIONES)), "NumHU": str(len(BACKLOG)),
    "PctBaseEnPlazo": "{:.0f}\\,\\%".format(EVM[5]["ev_sp"] / SP_BASE * 100),
    "SPrealSCinco": str(EVM[5]["ev_sp"]),
}
for k in ORDEN:
    macros["Hplan" + k] = str(HORAS_MIEMBRO_PLAN[k])
    macros["Hreal" + k] = str(HORAS_MIEMBRO_REAL[k])

with open(os.path.join(COMUN, "datos.tex"), "w", encoding="utf-8") as fh:
    fh.write("% Archivo generado por comun/generar_datos.py — no editar a mano\n")
    for k, v in macros.items():
        fh.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")

# --- Backlog completo ---
filas = []
for b in BACKLOG:
    filas.append(f"{b[0]} & {esc(b[2])} & {b[3]} & {b[4]} & {b[5]} & {b[6]} & {b[7]} & {esc(b[8])} \\\\ \\hline")
w("backlog.tex", r"""\begin{longtable}{@{}p{0.8cm}p{4.3cm}c c c c c p{4.0cm}@{}}
\caption{Product backlog priorizado (línea base + CR-05)}\label{tab:backlog}\\
\rowcolor{cdazul}\textcolor{white}{\textbf{ID}} & \textcolor{white}{\textbf{Historia de usuario}} & \textcolor{white}{\textbf{SP}} & \textcolor{white}{\textbf{Prior.}} & \textcolor{white}{\textbf{Sprint}} & \textcolor{white}{\textbf{Resp.}} & \textcolor{white}{\textbf{EDT}} & \textcolor{white}{\textbf{Criterio de aceptación}}\\ \hline
\endfirsthead
\rowcolor{cdazul}\textcolor{white}{\textbf{ID}} & \textcolor{white}{\textbf{Historia de usuario}} & \textcolor{white}{\textbf{SP}} & \textcolor{white}{\textbf{Prior.}} & \textcolor{white}{\textbf{Sprint}} & \textcolor{white}{\textbf{Resp.}} & \textcolor{white}{\textbf{EDT}} & \textcolor{white}{\textbf{Criterio de aceptación}}\\ \hline
\endhead
""" + "\n".join(filas) + "\n" + rf"\multicolumn{{2}}{{r}}{{\textbf{{Total línea base / con CR-05}}}} & \textbf{{{SP_BASE} / {SP_TOTAL}}} & \multicolumn{{5}}{{l}}{{}}\\" + "\n\\end{longtable}\n")

# --- Backlog plan vs real ---
filas = []
for b in BACKLOG:
    fp = fin_plan(b[5])
    fr = d(b[9])
    desv = (fr - fp).days
    est = "A tiempo" if desv <= 0 else ("Leve" if desv <= 3 else "Retrasada")
    if b[0] == "US21":
        est = "Cambio (CR-05)"
    filas.append(f"{b[0]} & {b[3]} & {b[5]} & {f(fp)} & {sprint_de_fecha(fr)} & {f(fr)} & {desv:+d} & {est} & {esc(b[10]) if b[10] else '--'} \\\\ \\hline")
w("backlog_real.tex", r"""\begin{longtable}{@{}c c c c c c r l >{\raggedright\arraybackslash}p{3.4cm}@{}}
\caption{Cumplimiento del backlog: plan vs. real}\label{tab:backlogreal}\\
\rowcolor{cdazul}\textcolor{white}{\textbf{ID}} & \textcolor{white}{\textbf{SP}} & \textcolor{white}{\textbf{Spr. plan}} & \textcolor{white}{\textbf{Fin plan}} & \textcolor{white}{\textbf{Spr. real}} & \textcolor{white}{\textbf{Fin real}} & \textcolor{white}{\textbf{Días}} & \textcolor{white}{\textbf{Estado}} & \textcolor{white}{\textbf{Observación}}\\ \hline
\endfirsthead
\rowcolor{cdazul}\textcolor{white}{\textbf{ID}} & \textcolor{white}{\textbf{SP}} & \textcolor{white}{\textbf{Spr. plan}} & \textcolor{white}{\textbf{Fin plan}} & \textcolor{white}{\textbf{Spr. real}} & \textcolor{white}{\textbf{Fin real}} & \textcolor{white}{\textbf{Días}} & \textcolor{white}{\textbf{Estado}} & \textcolor{white}{\textbf{Observación}}\\ \hline
\endhead
""" + "\n".join(filas) + "\n\\end{longtable}\n")

# --- EDT tabla ---
filas = []
for e in EDT:
    nivel = e[0].count(".")
    nombre = esc(e[1])
    if nivel == 0:
        filas.append(rf"\rowcolor{{cdgris}}\textbf{{{e[0]}}} & \textbf{{{nombre}}} & -- & \textbf{{{HORAS_PLAN}}} & \textbf{{{num(HORAS_PLAN*TARIFA)}}}\\ \hline")
    elif nivel == 1:
        filas.append(rf"\rowcolor{{cdceleste}}\textbf{{{e[0]}}} & \textbf{{{nombre}}} & {e[2]} & \textbf{{{e[3]}}} & \textbf{{{num(e[3]*TARIFA)}}}\\ \hline")
    else:
        filas.append(rf"\hspace{{1em}}{e[0]} & \hspace{{1em}}{nombre} & {e[2]} & {e[3]} & {num(e[3]*TARIFA)}\\ \hline")
w("edt.tex", r"""\begin{longtable}{@{}l p{8.6cm} c r r@{}}
\caption{Diccionario resumido de la EDT con horas y costo laboral planificado}\label{tab:edt}\\
\rowcolor{cdazul}\textcolor{white}{\textbf{Código}} & \textcolor{white}{\textbf{Paquete de trabajo}} & \textcolor{white}{\textbf{Resp.}} & \textcolor{white}{\textbf{Horas}} & \textcolor{white}{\textbf{Costo (S/)}}\\ \hline
\endfirsthead
\rowcolor{cdazul}\textcolor{white}{\textbf{Código}} & \textcolor{white}{\textbf{Paquete de trabajo}} & \textcolor{white}{\textbf{Resp.}} & \textcolor{white}{\textbf{Horas}} & \textcolor{white}{\textbf{Costo (S/)}}\\ \hline
\endhead
""" + "\n".join(filas) + "\n\\end{longtable}\n")

# --- Presupuesto ---
filas = []
for e in EDT:
    if e[0].count(".") == 1:
        filas.append(rf"{e[0]} {esc(e[1])} & Recurso humano & {e[3]} & h & {num(TARIFA)} & {num(e[3]*TARIFA)}\\")
filas.append(r"\hline")
for c in NO_LABORAL:
    filas.append(rf"{esc(c[0])} & {c[1]} & {c[2]} & {c[3]} & {num(c[4])} & {num(c[2]*c[4])}\\")
w("presupuesto.tex", r"""\begin{longtable}{@{}p{6.4cm} l r l r r@{}}
\caption{Presupuesto del proyecto (soles, S/)}\label{tab:presupuesto}\\
\rowcolor{cdazul}\textcolor{white}{\textbf{Partida}} & \textcolor{white}{\textbf{Categoría}} & \textcolor{white}{\textbf{Cant.}} & \textcolor{white}{\textbf{Unidad}} & \textcolor{white}{\textbf{C. unit.}} & \textcolor{white}{\textbf{Subtotal}}\\ \hline
\endfirsthead
\rowcolor{cdazul}\textcolor{white}{\textbf{Partida}} & \textcolor{white}{\textbf{Categoría}} & \textcolor{white}{\textbf{Cant.}} & \textcolor{white}{\textbf{Unidad}} & \textcolor{white}{\textbf{C. unit.}} & \textcolor{white}{\textbf{Subtotal}}\\ \hline
\endhead
""" + "\n".join(filas) + "\n\\hline\n" +
  rf"\multicolumn{{5}}{{r}}{{Costo laboral planificado ({HORAS_PLAN} h)}} & {num(COSTO_LABORAL_PLAN)}\\" + "\n" +
  rf"\multicolumn{{5}}{{r}}{{Costo no laboral planificado}} & {num(COSTO_NOLAB_PLAN)}\\" + "\n" +
  rf"\rowcolor{{cdceleste}}\multicolumn{{5}}{{r}}{{\textbf{{Presupuesto hasta la conclusión (BAC)}}}} & \textbf{{{num(BAC)}}}\\" + "\n" +
  rf"\multicolumn{{5}}{{r}}{{Reserva de contingencia (10\,\% — riesgos identificados)}} & {num(RESERVA_CONT)}\\" + "\n" +
  rf"\rowcolor{{cdceleste}}\multicolumn{{5}}{{r}}{{\textbf{{Línea base de costos}}}} & \textbf{{{num(LINEA_BASE)}}}\\" + "\n" +
  rf"\multicolumn{{5}}{{r}}{{Reserva de gestión (5\,\% — riesgos no identificados)}} & {num(RESERVA_GEST)}\\" + "\n" +
  rf"\rowcolor{{cdgris}}\multicolumn{{5}}{{r}}{{\textbf{{Presupuesto total del proyecto}}}} & \textbf{{{num(PRESUPUESTO_TOTAL)}}}\\" + "\n\\end{longtable}\n")

# --- Presupuesto por sprint (curva S) ---
filas = []
acum = 0
dias_mvp = (d("2026-02-08") - d("2026-01-01")).days + 1
for s in SPRINTS_PLAN:
    lab = s[4] * TARIFA
    if s[0] == "C":
        nolab = 0
    else:
        nd = (d(s[3]) - d(s[2])).days + 1
        nolab = COSTO_NOLAB_PLAN * nd / dias_mvp
    acum += lab + nolab
    filas.append(rf"{s[0]} & {esc(s[1])} & {f(d(s[2]))} -- {f(d(s[3]))} & {s[4]} & {num(lab + nolab)} & {num(acum)}\\ \hline")
w("presupuesto_sprint.tex", r"""\begin{tabular}{@{}l p{5.4cm} c r r r@{}}
\rowcolor{cdazul}\textcolor{white}{\textbf{Sprint}} & \textcolor{white}{\textbf{Objetivo}} & \textcolor{white}{\textbf{Periodo}} & \textcolor{white}{\textbf{Horas}} & \textcolor{white}{\textbf{Costo (S/)}} & \textcolor{white}{\textbf{Acumulado}}\\ \hline
""" + "\n".join(filas) + "\n\\end{tabular}\n")

# --- Horas por integrante ---
filas = []
for k in ORDEN:
    p, r = HORAS_MIEMBRO_PLAN[k], HORAS_MIEMBRO_REAL[k]
    filas.append(rf"{esc(EQUIPO[k][0])} & {k} & {p} & {r} & {r-p:+d} & {(r/p-1)*100:+.1f}\,\% & {num(r*TARIFA)}\\ \hline")
filas.append(rf"\rowcolor{{cdceleste}}\textbf{{Total}} & & \textbf{{{HORAS_PLAN}}} & \textbf{{{HORAS_REAL}}} & \textbf{{{HORAS_REAL-HORAS_PLAN:+d}}} & \textbf{{{(HORAS_REAL/HORAS_PLAN-1)*100:+.1f}\,\%}} & \textbf{{{num(HORAS_REAL*TARIFA)}}}\\")
w("horas.tex", r"""\begin{tabular}{@{}l c r r r r r@{}}
\rowcolor{cdazul}\textcolor{white}{\textbf{Integrante}} & \textcolor{white}{\textbf{Cód.}} & \textcolor{white}{\textbf{H plan}} & \textcolor{white}{\textbf{H real}} & \textcolor{white}{\textbf{Dif.}} & \textcolor{white}{\textbf{Desv.}} & \textcolor{white}{\textbf{Costo real (S/)}}\\ \hline
""" + "\n".join(filas) + "\n\\end{tabular}\n")

# --- Horas por sprint plan vs real ---
filas = []
plan_map = {s[0]: s for s in SPRINTS_PLAN}
for s in SPRINTS_REAL:
    hp = plan_map[s[0]][4] if s[0] in plan_map else 0
    nom = esc(plan_map[s[0]][1]) if s[0] in plan_map else "Recuperación (CR-06)"
    filas.append(rf"{s[0]} & {nom} & {f(d(s[1]))} -- {f(d(s[2]))} & {hp} & {s[3]} & {s[3]-hp:+d}\\ \hline")
filas.append(rf"\rowcolor{{cdceleste}}\multicolumn{{3}}{{r}}{{\textbf{{Total}}}} & \textbf{{{HORAS_PLAN}}} & \textbf{{{HORAS_REAL}}} & \textbf{{{HORAS_REAL-HORAS_PLAN:+d}}}\\")
w("horas_sprint.tex", r"""\begin{tabular}{@{}l p{5.0cm} c r r r@{}}
\rowcolor{cdazul}\textcolor{white}{\textbf{Sprint}} & \textcolor{white}{\textbf{Objetivo}} & \textcolor{white}{\textbf{Periodo real}} & \textcolor{white}{\textbf{H plan}} & \textcolor{white}{\textbf{H real}} & \textcolor{white}{\textbf{Dif.}}\\ \hline
""" + "\n".join(filas) + "\n\\end{tabular}\n")

# --- EVM ---
filas = []
for e in EVM:
    spi = f"{e['spi']:.2f}" if e["spi"] else "--"
    cpi = f"{e['cpi']:.2f}" if e["cpi"] else "--"
    color = ""
    if e["spi"] and e["spi"] < 0.8:
        color = r"\rowcolor{cdrojo!18}"
    elif e["spi"] and e["spi"] < 0.95:
        color = r"\rowcolor{cdamarillo!25}"
    filas.append(rf"{color}{e['et']} & {f(e['fecha'])} & {e['pv_sp']} & {e['ev_sp']} & {num(e['pv'],0)} & {num(e['ev'],0)} & {num(e['ac'],0)} & {num(e['sv'],0)} & {num(e['cv'],0)} & {spi} & {cpi}\\ \hline")
w("evm.tex", r"""\begin{tabular}{@{}c c r r r r r r r c c@{}}
\rowcolor{cdazul}\textcolor{white}{\textbf{Corte}} & \textcolor{white}{\textbf{Fecha}} & \textcolor{white}{\textbf{PV SP}} & \textcolor{white}{\textbf{EV SP}} & \textcolor{white}{\textbf{PV (S/)}} & \textcolor{white}{\textbf{EV (S/)}} & \textcolor{white}{\textbf{AC (S/)}} & \textcolor{white}{\textbf{SV}} & \textcolor{white}{\textbf{CV}} & \textcolor{white}{\textbf{SPI}} & \textcolor{white}{\textbf{CPI}}\\ \hline
""" + "\n".join(filas) + "\n\\end{tabular}\n")

# --- coordenadas para gráficos pgfplots ---
def coords(pares):
    return " ".join(f"({x},{y:.3f})" if isinstance(y, float) else f"({x},{y})" for x, y in pares)

idx = {e["et"]: i for i, e in enumerate(EVM)}
with open(os.path.join(TABLAS, "graficos.tex"), "w", encoding="utf-8") as fh:
    fh.write("% Archivo generado — coordenadas para pgfplots (x = índice de corte 0..8: S0..S8)\n")
    fh.write("\\newcommand{\\CoordPV}{" + coords([(i, e["pv_sp"]) for i, e in enumerate(EVM)]) + "}\n")
    fh.write("\\newcommand{\\CoordEV}{" + coords([(i, e["ev_sp"]) for i, e in enumerate(EVM)]) + "}\n")
    fh.write("\\newcommand{\\CoordEVtotal}{" + coords([(i, e["real_total"]) for i, e in enumerate(EVM)]) + "}\n")
    fh.write("\\newcommand{\\CoordBurnPlan}{" + coords([(i, SP_BASE - e["pv_sp"]) for i, e in enumerate(EVM)]) + "}\n")
    fh.write("\\newcommand{\\CoordBurnReal}{" + coords([(i, SP_BASE - e["ev_sp"]) for i, e in enumerate(EVM)]) + "}\n")
    fh.write("\\newcommand{\\CoordSPI}{" + coords([(i, e["spi"]) for i, e in enumerate(EVM) if e["spi"]]) + "}\n")
    fh.write("\\newcommand{\\CoordCPI}{" + coords([(i, e["cpi"]) for i, e in enumerate(EVM) if e["cpi"]]) + "}\n")
    fh.write("\\newcommand{\\CoordPVsoles}{" + coords([(i, round(e["pv"])) for i, e in enumerate(EVM)]) + "}\n")
    fh.write("\\newcommand{\\CoordEVsoles}{" + coords([(i, round(e["ev"])) for i, e in enumerate(EVM)]) + "}\n")
    fh.write("\\newcommand{\\CoordPres}{" + coords([(i, round(sum(PRES_SPRINT[x[0]] for x in SPRINTS_PLAN[:i+1]))) for i in range(6)]) + "}\n")
    fh.write("\\newcommand{\\CoordACsoles}{" + coords([(i, round(e["ac"])) for i, e in enumerate(EVM)]) + "}\n")
    # velocidad por sprint (SP completados en el sprint, todos los SP)
    vel = []
    prev = 0
    for i, e in enumerate(EVM):
        vel.append((i, e["real_total"] - prev))
        prev = e["real_total"]
    plan_vel = []
    prev = 0
    for i, e in enumerate(EVM):
        plan_vel.append((i, e["pv_sp"] - prev))
        prev = e["pv_sp"]
    fh.write("\\newcommand{\\CoordVelReal}{" + coords(vel) + "}\n")
    fh.write("\\newcommand{\\CoordVelPlan}{" + coords(plan_vel) + "}\n")
    fh.write("\\newcommand{\\CoordHplan}{" + coords([(i, plan_map[s[0]][4] if s[0] in plan_map else 0) for i, s in enumerate(SPRINTS_REAL[:-1])]) + "}\n")
    fh.write("\\newcommand{\\CoordHreal}{" + coords([(i, s[3]) for i, s in enumerate(SPRINTS_REAL[:-1])]) + "}\n")

# --- Riesgos (planificación) ---
def nivel(p, i):
    s = p * i
    if s >= 15:
        return s, r"\cellcolor{cdrojo!55}Alto"
    if s >= 8:
        return s, r"\cellcolor{cdamarillo!60}Medio"
    return s, r"\cellcolor{cdverde!45}Bajo"


filas = []
for r in sorted(RIESGOS, key=lambda x: -x[3] * x[4]):
    s, n = nivel(r[3], r[4])
    filas.append(rf"{r[0]} & {esc(r[1])} & {r[2]} & {r[3]} & {r[4]} & {s} & {n} & {r[5]} & {esc(r[6])} & {r[7]}\\ \hline")
w("riesgos.tex", r"""\begin{longtable}{@{}c >{\raggedright\arraybackslash}p{3.0cm} >{\raggedright\arraybackslash}p{1.6cm} c c c c >{\raggedright\arraybackslash}p{1.5cm} >{\raggedright\arraybackslash}p{3.3cm} c@{}}
\caption{Registro de riesgos — línea base (ordenado por exposición P$\times$I)}\label{tab:riesgos}\\
\rowcolor{cdazul}\textcolor{white}{\textbf{ID}} & \textcolor{white}{\textbf{Riesgo}} & \textcolor{white}{\textbf{Categ.}} & \textcolor{white}{\textbf{P}} & \textcolor{white}{\textbf{I}} & \textcolor{white}{\textbf{P$\times$I}} & \textcolor{white}{\textbf{Nivel}} & \textcolor{white}{\textbf{Estrategia}} & \textcolor{white}{\textbf{Respuesta planificada}} & \textcolor{white}{\textbf{Dueño}}\\ \hline
\endfirsthead
\rowcolor{cdazul}\textcolor{white}{\textbf{ID}} & \textcolor{white}{\textbf{Riesgo}} & \textcolor{white}{\textbf{Categ.}} & \textcolor{white}{\textbf{P}} & \textcolor{white}{\textbf{I}} & \textcolor{white}{\textbf{P$\times$I}} & \textcolor{white}{\textbf{Nivel}} & \textcolor{white}{\textbf{Estrategia}} & \textcolor{white}{\textbf{Respuesta planificada}} & \textcolor{white}{\textbf{Dueño}}\\ \hline
\endhead
""" + "\n".join(filas) + "\n\\end{longtable}\n")

# Matriz de calor P x I con IDs
celdas = {}
for r in RIESGOS:
    celdas.setdefault((r[3], r[4]), []).append(r[0])
celdas_res = {}
for r in RIESGOS:
    celdas_res.setdefault((r[10], r[11]), []).append(r[0])


def matriz(cel, titulo):
    out = [r"\begin{tabular}{@{}c|*{5}{>{\centering\arraybackslash}m{1.75cm}|}@{}}", rf"\multicolumn{{6}}{{c}}{{\textbf{{{titulo}}}}}\\[2pt]", r"\cline{2-6}"]
    for p in range(5, 0, -1):
        fila = [rf"\textbf{{P={p}}}"]
        for i in range(1, 6):
            s = p * i
            col = "cdrojo!55" if s >= 15 else ("cdamarillo!60" if s >= 8 else "cdverde!45")
            txt = r"\scriptsize " + ", ".join(cel.get((p, i), []))
            fila.append(rf"\cellcolor{{{col}}}\rule{{0pt}}{{0.8cm}}{txt}")
        out.append(" & ".join(fila) + r"\\ \cline{2-6}")
    out.append(r"\multicolumn{1}{c}{} & \multicolumn{1}{c}{\textbf{I=1}} & \multicolumn{1}{c}{\textbf{I=2}} & \multicolumn{1}{c}{\textbf{I=3}} & \multicolumn{1}{c}{\textbf{I=4}} & \multicolumn{1}{c}{\textbf{I=5}}\\")
    out.append(r"\end{tabular}")
    return "\n".join(out) + "\n"


w("matriz_calor.tex", matriz(celdas, "Exposición inicial"))
w("matriz_calor_residual.tex", matriz(celdas_res, "Exposición residual (cierre)"))

# --- Seguimiento de riesgos ---
filas = []
for r in RIESGOS:
    s0 = r[3] * r[4]
    s1 = r[10] * r[11]
    filas.append(rf"{r[0]} & {s0} & {s1} & {'Sí' if r[12] else 'No'} & {esc(r[9])} & {esc(r[13])}\\ \hline")
w("riesgos_seguimiento.tex", r"""\begin{longtable}{@{}c c c c >{\raggedright\arraybackslash}p{2.4cm} >{\raggedright\arraybackslash}p{6.4cm}@{}}
\caption{Seguimiento del registro de riesgos durante la ejecución}\label{tab:riesgosseg}\\
\rowcolor{cdazul}\textcolor{white}{\textbf{ID}} & \textcolor{white}{\textbf{Exp. ini.}} & \textcolor{white}{\textbf{Exp. res.}} & \textcolor{white}{\textbf{¿Ocurrió?}} & \textcolor{white}{\textbf{Estado}} & \textcolor{white}{\textbf{Seguimiento / evidencia}}\\ \hline
\endfirsthead
\rowcolor{cdazul}\textcolor{white}{\textbf{ID}} & \textcolor{white}{\textbf{Exp. ini.}} & \textcolor{white}{\textbf{Exp. res.}} & \textcolor{white}{\textbf{¿Ocurrió?}} & \textcolor{white}{\textbf{Estado}} & \textcolor{white}{\textbf{Seguimiento / evidencia}}\\ \hline
\endhead
""" + "\n".join(filas) + "\n\\end{longtable}\n")
EXP_INI = sum(r[3] * r[4] for r in RIESGOS)
EXP_RES = sum(r[10] * r[11] for r in RIESGOS)
with open(os.path.join(COMUN, "datos.tex"), "a", encoding="utf-8") as fh:
    fh.write(f"\\newcommand{{\\ExpIni}}{{{EXP_INI}}}\n\\newcommand{{\\ExpRes}}{{{EXP_RES}}}\n")
    fh.write("\\newcommand{\\RedExp}{" + f"{(1-EXP_RES/EXP_INI)*100:.0f}" + "\\,\\%}\n")

# --- Cambios ---
filas = []
for c in CAMBIOS:
    dec = c[8]
    colr = "cdverde!35" if dec == "Aprobado" else ("cdamarillo!45" if dec.startswith("Diferido") else "cdrojo!30")
    filas.append(rf"{c[0]} & {f(d(c[1]))} & {c[2]} & {c[3]} & {esc(c[4])} & {esc(c[5])} & {esc(c[6])} & {esc(c[7])} & \cellcolor{{{colr}}}{esc(dec)} & {esc(c[10])}\\ \hline")
w("cambios.tex", r"""\begin{longtable}{@{}c c c >{\raggedright\arraybackslash}p{3.1cm} >{\raggedright\arraybackslash}p{2.5cm} >{\raggedright\arraybackslash}p{1.4cm} >{\raggedright\arraybackslash}p{1.2cm} >{\raggedright\arraybackslash}p{1.6cm} >{\raggedright\arraybackslash}p{1.4cm} >{\raggedright\arraybackslash}p{1.75cm}@{}}
\caption{Registro de control de cambios}\label{tab:cambios}\\
\rowcolor{cdazul}\textcolor{white}{\textbf{ID}} & \textcolor{white}{\textbf{Fecha}} & \textcolor{white}{\textbf{Solic.}} & \textcolor{white}{\textbf{Descripción}} & \textcolor{white}{\textbf{Justificación}} & \textcolor{white}{\textbf{Alcance}} & \textcolor{white}{\textbf{Tiempo}} & \textcolor{white}{\textbf{Costo}} & \textcolor{white}{\textbf{Decisión}} & \textcolor{white}{\textbf{Línea base}}\\ \hline
\endfirsthead
\rowcolor{cdazul}\textcolor{white}{\textbf{ID}} & \textcolor{white}{\textbf{Fecha}} & \textcolor{white}{\textbf{Solic.}} & \textcolor{white}{\textbf{Descripción}} & \textcolor{white}{\textbf{Justificación}} & \textcolor{white}{\textbf{Alcance}} & \textcolor{white}{\textbf{Tiempo}} & \textcolor{white}{\textbf{Costo}} & \textcolor{white}{\textbf{Decisión}} & \textcolor{white}{\textbf{Línea base}}\\ \hline
\endhead
""" + "\n".join(filas) + "\n\\end{longtable}\n")

# --- Acciones correctivas ---
filas = []
for a in ACCIONES:
    filas.append(rf"{a[0]} & {f(d(a[1]))} & {a[2]} & {esc(a[3])} & {a[4]} & {a[5]} & {f(d(a[6]))} & {esc(a[7])}\\ \hline")
w("acciones.tex", r"""\begin{longtable}{@{}c c c >{\raggedright\arraybackslash}p{2.8cm} >{\raggedright\arraybackslash}p{3.2cm} c c >{\raggedright\arraybackslash}p{1.8cm}@{}}
\caption{Registro de decisiones y acciones correctivas/preventivas}\label{tab:acciones}\\
\rowcolor{cdazul}\textcolor{white}{\textbf{ID}} & \textcolor{white}{\textbf{Fecha}} & \textcolor{white}{\textbf{Tipo}} & \textcolor{white}{\textbf{Desviación / disparador}} & \textcolor{white}{\textbf{Decisión / acción}} & \textcolor{white}{\textbf{Resp.}} & \textcolor{white}{\textbf{Cierre}} & \textcolor{white}{\textbf{Resultado}}\\ \hline
\endfirsthead
\rowcolor{cdazul}\textcolor{white}{\textbf{ID}} & \textcolor{white}{\textbf{Fecha}} & \textcolor{white}{\textbf{Tipo}} & \textcolor{white}{\textbf{Desviación / disparador}} & \textcolor{white}{\textbf{Decisión / acción}} & \textcolor{white}{\textbf{Resp.}} & \textcolor{white}{\textbf{Cierre}} & \textcolor{white}{\textbf{Resultado}}\\ \hline
\endhead
""" + "\n".join(filas) + "\n\\end{longtable}\n")

# --- Tablero (snapshot por sprint) ---
TODAS = []
for b in BACKLOG:
    TODAS.append(dict(id=b[0], titulo=b[2], resp=b[6], sp=b[3], sprint_plan=b[5], fin_real=d(b[9]), edt=b[7], tipo="Historia"))
for g in TAREAS_GESTION:
    TODAS.append(dict(id=g[0], titulo=g[1], resp=g[2], sp=0, sprint_plan=g[3], fin_real=d(g[4]), edt=g[5], tipo="Gestión"))


def estado_en(t, corte, inicio_sprint):
    if t["fin_real"] <= corte:
        return "Hecho"
    # iniciada si su sprint planificado ya empezó
    plan_ini = {s[0]: d(s[2]) for s in SPRINTS_PLAN}
    ini = plan_ini.get(t["sprint_plan"], d("2026-12-01"))
    if ini <= corte:
        fin_sp = {s[0]: d(s[3]) for s in SPRINTS_PLAN}.get(t["sprint_plan"], corte)
        continua = t["id"] in ("G10", "G11", "G12", "G13", "G14")
        if continua or fin_sp >= corte or (t["fin_real"] - corte).days <= 7:
            return "En progreso"
        return "Por hacer"
    return "Backlog"


def snapshot(corte_str, titulo):
    corte = d(corte_str)
    cols = {"Backlog": [], "Por hacer": [], "En progreso": [], "Hecho": []}
    for t in TODAS:
        if t["tipo"] == "Gestión" and t["sprint_plan"] == "C" and corte < d("2026-12-01"):
            cols["Backlog"].append(t)
            continue
        cols[estado_en(t, corte, None)].append(t)

    def celda(lst):
        return ", ".join(rf"\textbf{{{t['id']}}} ({t['resp']})" for t in lst) or "--"
    hechos_sp = sum(t["sp"] for t in cols["Hecho"])
    return (rf"\begin{{tabular}}{{@{{}}*{{4}}{{>{{\raggedright\arraybackslash}}p{{3.7cm}}|}}@{{}}}}" "\n"
            rf"\multicolumn{{4}}{{l}}{{\textbf{{{titulo}}} — corte {f(corte)} — SP terminados: {hechos_sp}}}\\ \hline" "\n"
            r"\rowcolor{cdgris}\textbf{Backlog} & \textbf{Por hacer} & \textbf{En progreso} & \textbf{Hecho}\\ \hline" "\n" +
            celda(cols["Backlog"]) + r" & " + celda(cols["Por hacer"]) +
            r" & " + celda(cols["En progreso"]) + r" & " + celda(cols["Hecho"]) + r"\\ \hline" "\n" +
            r"\end{tabular}" "\n")


snap = ""
for c, t in [("2026-01-11", "Tablero al cierre de S1"), ("2026-01-18", "Tablero al cierre de S2"),
             ("2026-01-25", "Tablero al cierre de S3"), ("2026-02-08", "Tablero al cierre de S5 (fin de línea base)"),
             ("2026-02-22", "Tablero al cierre de S7"), ("2026-02-27", "Tablero al cierre de S8 (release v1.0)")]:
    snap += snapshot(c, t) + "\n\\vspace{0.5em}\n\n"
w("tablero_snapshots.tex", snap)

# tarjetas por responsable
filas = []
for k in ORDEN:
    hu = [t for t in TODAS if t["resp"] == k and t["tipo"] == "Historia"]
    ge = [t for t in TODAS if t["resp"] == k and t["tipo"] == "Gestión"]
    filas.append(rf"{esc(EQUIPO[k][0])} & {', '.join(t['id'] for t in hu)} & {sum(t['sp'] for t in hu)} & {', '.join(t['id'] for t in ge)} & {len(hu)+len(ge)}\\ \hline")
w("tarjetas_resp.tex", r"""\begin{tabular}{@{}p{4.2cm} p{3.8cm} c p{3.6cm} c@{}}
\rowcolor{cdazul}\textcolor{white}{\textbf{Integrante}} & \textcolor{white}{\textbf{Historias (producto)}} & \textcolor{white}{\textbf{SP}} & \textcolor{white}{\textbf{Tareas de gestión}} & \textcolor{white}{\textbf{Tarjetas}}\\ \hline
""" + "\n".join(filas) + "\n\\end{tabular}\n")

# PRs reales del repositorio (evidencia del flujo de trabajo)
PRS = [
    (1, "2026-01-07", "back-auth"), (2, "2026-01-09", "front-homePage"), (3, "2026-01-10", "back-auth"),
    (4, "2026-01-10", "front-homePage"), (5, "2026-01-10", "back-onboarding"), (6, "2026-01-11", "main"),
    (7, "2026-01-11", "back-petsFeedback"), (8, "2026-01-11", "back-minigames"), (9, "2026-01-11", "back-userProgression"),
    (10, "2026-01-12", "front-onboarding"), (11, "2026-01-14", "front-dashboard"), (12, "2026-01-15", "autenticacionGlobal"),
    (13, "2026-01-16", "front-modules"), (14, "2026-01-17", "integration"), (15, "2026-01-18", "front-petIntegration"),
    (16, "2026-01-20", "front-audioIntegration"), (17, "2026-01-20", "fix-bugDeploy"), (18, "2026-01-20", "front-fixRouting"),
    (19, "2026-01-20", "fixSound"), (20, "2026-01-20", "fixSound"), (21, "2026-01-20", "tour"), (22, "2026-01-20", "tour"),
    (24, "2026-02-13", "quizz"), (25, "2026-02-13", "quizz"), (26, "2026-02-13", "quizz"),
    (27, "2026-02-14", "front-fixStyles"), (28, "2026-02-14", "front-fixStyles"), (29, "2026-02-18", "back-fixStoryMode"),
    (30, "2026-02-22", "global-achievements"), (31, "2026-02-23", "feature/stoyModeLimits"), (32, "2026-02-24", "front-fixStyles"),
    (33, "2026-02-27", "global-achievements"), (34, "2026-02-27", "copilot/update-readme-docs"),
]
PR_HU = {"back-auth": "US01", "front-homePage": "US01, US02", "back-onboarding": "US03", "main": "--", "back-petsFeedback": "US05",
         "back-minigames": "US06", "back-userProgression": "US04", "front-onboarding": "US03", "front-dashboard": "US09",
         "autenticacionGlobal": "US07, US08", "front-modules": "US10", "integration": "US08, US09", "front-petIntegration": "US12",
         "front-audioIntegration": "US21", "fix-bugDeploy": "US13", "front-fixRouting": "US13", "fixSound": "US21", "tour": "US20, US21",
         "quizz": "US14", "front-fixStyles": "US20", "back-fixStoryMode": "US11, US17", "global-achievements": "US15",
         "feature/stoyModeLimits": "US16", "copilot/update-readme-docs": "US19"}
filas = []
mitad = (len(PRS) + 1) // 2
for i in range(mitad):
    a = PRS[i]
    izq = rf"\#{a[0]} & {f(d(a[1]))} & \texttt{{\detokenize{{{a[2]}}}}} & {PR_HU[a[2]]}"
    if i + mitad < len(PRS):
        b = PRS[i + mitad]
        der = rf"\#{b[0]} & {f(d(b[1]))} & \texttt{{\detokenize{{{b[2]}}}}} & {PR_HU[b[2]]}"
    else:
        der = " & & & "
    filas.append(izq + " & " + der + r"\\ \hline")
w("prs.tex", r"""\begin{tabular}{@{}c c l c|c c l c@{}}
\rowcolor{cdazul}\textcolor{white}{\textbf{PR}} & \textcolor{white}{\textbf{Fecha}} & \textcolor{white}{\textbf{Rama}} & \textcolor{white}{\textbf{HU}} & \textcolor{white}{\textbf{PR}} & \textcolor{white}{\textbf{Fecha}} & \textcolor{white}{\textbf{Rama}} & \textcolor{white}{\textbf{HU}}\\ \hline
""" + "\n".join(filas) + "\n\\end{tabular}\n")

# ===========================================================================
#                           HOJAS DE CÁLCULO
# ===========================================================================
AZUL = PatternFill("solid", fgColor="1F3A68")
CEL = PatternFill("solid", fgColor="DCE8F7")
BLANCO = Font(color="FFFFFF", bold=True)
B = Border(*(Side(style="thin", color="999999"),) * 4)


def hoja(ws, cab, filas, anchos):
    ws.append(cab)
    for c in ws[1]:
        c.fill, c.font, c.alignment, c.border = AZUL, BLANCO, Alignment(wrap_text=True, vertical="center"), B
    for fl in filas:
        ws.append(list(fl))
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = B
    for i, a in enumerate(anchos, 1):
        ws.column_dimensions[get_column_letter(i)].width = a
    ws.freeze_panes = "A2"


def limpio(s):
    return str(s).replace("\\_", "_")


# Presupuesto con fórmulas
wb = Workbook()
ws = wb.active
ws.title = "Presupuesto"
hoja(ws, ["Código EDT / Partida", "Categoría", "Cantidad", "Unidad", "Costo unitario (S/)", "Subtotal (S/)", "Real (S/)"], [], [52, 18, 10, 12, 18, 16, 14])
r = 2
for e in EDT:
    if e[0].count(".") == 1:
        ws.append([f"{e[0]} {e[1]}", "Recurso humano", e[3], "h", TARIFA, f"=C{r}*E{r}", None])
        r += 1
for c in NO_LABORAL:
    ws.append([c[0], c[1], c[2], c[3], round(c[4], 4), f"=C{r}*E{r}", round(c[5], 2)])
    r += 1
ultimo = r - 1
ws.append(["Costo laboral real", "Recurso humano", HORAS_REAL, "h", TARIFA, None, f"=C{r}*E{r}"]); r += 1
ws.append([]); r += 1
ws.append(["BAC (presupuesto hasta la conclusión)", None, None, None, None, f"=SUM(F2:F{ultimo})", f"=SUM(G2:G{r-2})"]); fila_bac = r; r += 1
ws.append(["Reserva de contingencia (10%)", None, None, None, None, f"=ROUND(F{fila_bac}*0.10,2)", None]); r += 1
ws.append(["Línea base de costos", None, None, None, None, f"=F{fila_bac}+F{fila_bac+1}", None]); r += 1
ws.append(["Reserva de gestión (5%)", None, None, None, None, f"=ROUND(F{fila_bac}*0.05,2)", None]); r += 1
ws.append(["PRESUPUESTO TOTAL", None, None, None, None, f"=F{fila_bac+2}+F{fila_bac+3}", None])
for row in ws.iter_rows(min_row=fila_bac, max_row=fila_bac + 4):
    for c in row:
        c.font = Font(bold=True)
        c.fill = CEL
for row in ws.iter_rows(min_row=2, min_col=5, max_col=7):
    for c in row:
        c.number_format = '#,##0.00'

ws2 = wb.create_sheet("Por sprint")
hoja(ws2, ["Sprint", "Objetivo", "Inicio", "Fin", "Horas plan", "Horas real", "Costo laboral plan (S/)", "Costo laboral real (S/)"], [], [8, 42, 12, 12, 12, 12, 20, 20])
for i, s in enumerate(SPRINTS_REAL, 2):
    p = plan_map.get(s[0])
    ws2.append([s[0], p[1] if p else "Recuperación (CR-06)", s[1], s[2], p[4] if p else 0, s[3], f"=E{i}*{TARIFA}", f"=F{i}*{TARIFA}"])
n = len(SPRINTS_REAL) + 1
ws2.append(["Total", None, None, None, f"=SUM(E2:E{n})", f"=SUM(F2:F{n})", f"=SUM(G2:G{n})", f"=SUM(H2:H{n})"])

ws3 = wb.create_sheet("EVM")
hoja(ws3, ["Corte", "Fecha", "PV (SP)", "EV (SP)", "PV (S/)", "EV (S/)", "AC (S/)", "SV (S/)", "CV (S/)", "SPI", "CPI"], [], [8, 12, 9, 9, 12, 12, 12, 12, 12, 8, 8])
for i, e in enumerate(EVM, 2):
    ws3.append([e["et"], f(e["fecha"]), e["pv_sp"], e["ev_sp"], round(e["pv"], 2), round(e["ev"], 2), round(e["ac"], 2),
                f"=F{i}-E{i}", f"=F{i}-G{i}", f"=IF(E{i}=0,\"\",ROUND(F{i}/E{i},2))", f"=ROUND(F{i}/G{i},2)"])

ws4 = wb.create_sheet("Horas por integrante")
hoja(ws4, ["Integrante", "Rol", "Horas plan", "Horas real", "Diferencia", "Costo real (S/)"], [], [36, 44, 12, 12, 12, 16])
for i, k in enumerate(ORDEN, 2):
    ws4.append([EQUIPO[k][0], EQUIPO[k][1], HORAS_MIEMBRO_PLAN[k], HORAS_MIEMBRO_REAL[k], f"=D{i}-C{i}", f"=D{i}*{TARIFA}"])
wb.save(os.path.join(RAIZ, "02-planificacion", "presupuesto.xlsx"))

# Matriz de riesgos
wb = Workbook()
ws = wb.active
ws.title = "Registro de riesgos"
hoja(ws, ["ID", "Riesgo", "Categoría", "Prob. (1-5)", "Impacto (1-5)", "Exposición", "Estrategia", "Respuesta", "Dueño",
          "Disparador", "Estado", "P residual", "I residual", "Exp. residual", "¿Materializado?", "Seguimiento"], [],
     [6, 46, 13, 10, 10, 10, 14, 46, 8, 28, 22, 10, 10, 11, 13, 50])
for i, rr in enumerate(RIESGOS, 2):
    ws.append([rr[0], rr[1], rr[2], rr[3], rr[4], f"=D{i}*E{i}", rr[5], rr[6], EQUIPO[rr[7]][0], rr[8], rr[9], rr[10], rr[11],
               f"=L{i}*M{i}", "Sí" if rr[12] else "No", rr[13]])
ws2 = wb.create_sheet("Escalas")
hoja(ws2, ["Valor", "Probabilidad", "Impacto (alcance / tiempo / costo)"], [
    (1, "Muy baja (< 10 %)", "Insignificante: < 1 día, < 1 % costo"),
    (2, "Baja (10–30 %)", "Menor: 1–3 días, 1–5 % costo"),
    (3, "Media (30–50 %)", "Moderado: 1 semana, 5–10 % costo"),
    (4, "Alta (50–70 %)", "Mayor: 2 semanas, 10–20 % costo"),
    (5, "Muy alta (> 70 %)", "Crítico: > 2 semanas, > 20 % costo o daño a menores"),
], [8, 24, 54])
ws2.append([])
ws2.append(["Exposición", "Nivel", "Tratamiento"])
ws2.append(["15–25", "Alto", "Respuesta inmediata, revisión semanal"])
ws2.append(["8–14", "Medio", "Respuesta planificada, revisión por sprint"])
ws2.append(["1–7", "Bajo", "Monitorear"])
wb.save(os.path.join(RAIZ, "02-planificacion", "matriz-riesgos.xlsx"))

# Registro de cambios + acciones
wb = Workbook()
ws = wb.active
ws.title = "Control de cambios"
hoja(ws, ["ID", "Fecha", "Solicitante", "Descripción", "Justificación", "Impacto alcance", "Impacto tiempo", "Impacto costo",
          "Decisión CCB", "Fecha decisión", "Línea base actualizada"], [], [8, 12, 30, 50, 40, 18, 16, 26, 22, 14, 20])
for c in CAMBIOS:
    ws.append([c[0], f(d(c[1])), EQUIPO[c[2]][0], limpio(c[3]), c[4], c[5], c[6], c[7], c[8], f(d(c[9])), c[10]])
ws2 = wb.create_sheet("Acciones correctivas")
hoja(ws2, ["ID", "Fecha", "Tipo", "Desviación", "Decisión / acción", "Responsable", "Fecha cierre", "Resultado"], [],
     [8, 12, 12, 46, 50, 30, 12, 30])
for a in ACCIONES:
    ws2.append([a[0], f(d(a[1])), a[2], a[3], limpio(a[4]), EQUIPO[a[5]][0], f(d(a[6])), a[7]])
wb.save(os.path.join(RAIZ, "03-ejecucion-y-control", "registro-cambios.xlsx"))

# Backlog / tablero
wb = Workbook()
ws = wb.active
ws.title = "Product backlog"
hoja(ws, ["ID", "Épica", "Historia de usuario", "SP", "MoSCoW", "Sprint plan", "Responsable", "EDT", "Criterio de aceptación",
          "Fin planificado", "Fin real", "Desviación (días)", "Observación"], [], [7, 16, 50, 6, 9, 10, 30, 8, 50, 13, 13, 12, 40])
for i, b in enumerate(BACKLOG, 2):
    ws.append([b[0], b[1], b[2], b[3], b[4], b[5], EQUIPO[b[6]][0], b[7], b[8], f(fin_plan(b[5])), f(d(b[9])),
               (d(b[9]) - fin_plan(b[5])).days, b[10]])
ws2 = wb.create_sheet("Tareas de gestión")
hoja(ws2, ["ID", "Tarea", "Responsable", "Sprint", "Fecha de cierre", "EDT"], [], [7, 50, 30, 8, 14, 8])
for g in TAREAS_GESTION:
    ws2.append([g[0], g[1], EQUIPO[g[2]][0], g[3], f(d(g[4])), g[5]])
wb.save(os.path.join(RAIZ, "02-planificacion", "product-backlog.xlsx"))

# CSV importable al tablero (GitHub Projects / Trello / Jira)
with open(os.path.join(RAIZ, "03-ejecucion-y-control", "evidencias-tablero", "tablero-cyberdojo.csv"), "w", newline="", encoding="utf-8-sig") as fh:
    wr = csv.writer(fh)
    wr.writerow(["ID", "Title", "Type", "Assignee", "Story Points", "Sprint (plan)", "Status", "Closed at", "WBS", "Labels"])
    for t in TODAS:
        wr.writerow([t["id"], t["titulo"], t["tipo"], EQUIPO[t["resp"]][0], t["sp"], t["sprint_plan"],
                     "Done" if t["fin_real"] <= date(2026, 12, 15) else "In progress", f(t["fin_real"]), t["edt"],
                     "gestion" if t["tipo"] == "Gestión" else "producto"])

# Plantilla de tabulación de validación (vacía: se llena con datos reales de campo)
wb = Workbook()
ws = wb.active
ws.title = "Encuesta padres-docentes"
cab = ["N.°", "Fecha", "Perfil (padre/madre/docente)", "Edad del niño(s)", "Distrito/colegio"] + [f"P{i}" for i in range(1, 13)] + ["Comentario abierto"]
hoja(ws, cab, [], [5, 12, 22, 12, 20] + [6] * 12 + [40])
for i in range(1, 31):
    ws.append([i])
ws.append([])
ws.append(["Promedio", None, None, None, None] + [f"=IFERROR(AVERAGE({get_column_letter(c)}2:{get_column_letter(c)}31),\"\")" for c in range(6, 18)])
ws2 = wb.create_sheet("Prueba de usabilidad")
hoja(ws2, ["N.°", "Fecha", "Edad", "Escenario jugado", "Tarea completada (S/N)", "Tiempo (min)", "Errores", "Reveló dato (S/N)",
           "Ganó partida (S/N)", "Agrado 1-5 (caritas)", "Observación del facilitador"], [], [5, 12, 7, 24, 14, 10, 9, 14, 14, 14, 40])
for i in range(1, 16):
    ws2.append([i])
ws3 = wb.create_sheet("Entrevistas")
hoja(ws3, ["N.°", "Fecha", "Entrevistado (cargo)", "Institución", "Problema percibido", "Uso actual de herramientas",
           "Disposición a usar/pagar", "Hallazgo clave"], [], [5, 12, 24, 24, 40, 36, 30, 40])
for i in range(1, 9):
    ws3.append([i])
wb.save(os.path.join(RAIZ, "01-inicio-y-viabilidad", "validacion-usuarios", "tabulacion-validacion.xlsx"))

print("BAC", round(BAC, 2), "LB", round(LINEA_BASE, 2), "TOTAL", round(PRESUPUESTO_TOTAL, 2))
print("AC", round(AC_TOTAL, 2), "EAC", round(EAC, 2), "Horas", HORAS_PLAN, HORAS_REAL)
for e in EVM:
    print(e["et"], f(e["fecha"]), e["pv_sp"], e["ev_sp"], e["real_total"], round(e["pv"]), round(e["ev"]), round(e["ac"]),
          round(e["spi"], 2) if e["spi"] else None, round(e["cpi"], 2))
print("SP base", SP_BASE, "total", SP_TOTAL, "exp", EXP_INI, EXP_RES)

# ---------------------------------------------------------------------------
# Diagrama de la EDT (TikZ) y matriz RACI
# ---------------------------------------------------------------------------
nivel1 = [e for e in EDT if e[0].count(".") == 1]
out = [r"\begin{tikzpicture}[x=3.45cm,y=1cm,",
       r" raiz/.style={draw=cdazul,fill=cdazul,text=white,rounded corners=2pt,font=\small\bfseries,align=center,text width=9cm,minimum height=0.9cm},",
       r" n1/.style={draw=cdazul,fill=cdceleste,rounded corners=2pt,font=\scriptsize\bfseries,align=center,text width=2.95cm,minimum height=1.35cm},",
       r" n2/.style={draw=cdazul!60,fill=white,rounded corners=1pt,font=\tiny,align=left,text width=2.75cm,minimum height=0.9cm,inner sep=2pt}]"]
out.append(rf"\node[raiz] (R) at (3,1.6) {{1. {esc(EDT[0][1])}\\[-1pt]\scriptsize {HORAS_PLAN} h · {soles(BAC)}}};")
for i, p in enumerate(nivel1):
    out.append(rf"\node[n1] (N{i}) at ({i},0) {{{p[0]} {esc(p[1])}\\[-1pt]\tiny {p[3]} h · {p[2]}}};")
    out.append(rf"\draw[cdazul] (R.south) -- ++(0,-0.25) -| (N{i}.north);")
    hijos = [e for e in EDT if e[0].startswith(p[0] + ".") and e[0].count(".") == 2]
    for j, h in enumerate(hijos):
        y = -1.35 - j * 1.08
        out.append(rf"\node[n2] (N{i}_{j}) at ({i}+0.06,{y}) {{\textbf{{{h[0]}}} {esc(h[1])} ({h[3]} h, {h[2]})}};")
        out.append(rf"\draw[cdazul!60] ([xshift=-1.45cm]N{i}.south) |- (N{i}_{j}.west);")
out.append(r"\end{tikzpicture}")
w("edt_arbol.tex", "\n".join(out) + "\n")

# RACI: entregables x integrantes (+ patrocinador)
RACI = [
    ("Acta de constitución y caso de negocio", "1.1.1", {"JC": "A/R", "DH": "C", "MA": "C", "EC": "C", "MR": "C", "PA": "I"}),
    ("Validación de necesidad y usuarios", "1.1.1", {"JC": "A/R", "DH": "R", "MA": "C", "EC": "R", "MR": "R", "PA": "I"}),
    ("Estudio de viabilidad", "1.1.1", {"JC": "A/R", "DH": "I", "MA": "C", "EC": "C", "MR": "R", "PA": "I"}),
    ("Alcance, EDT y product backlog", "1.1.2", {"JC": "A", "DH": "C", "MA": "R", "EC": "C", "MR": "C", "PA": "I"}),
    ("Cronograma y plan de sprints", "1.1.2", {"JC": "A", "DH": "R", "MA": "C", "EC": "C", "MR": "C", "PA": "I"}),
    ("Plan de recursos y RACI", "1.1.2", {"JC": "A", "DH": "R", "MA": "I", "EC": "I", "MR": "I", "PA": "I"}),
    ("Presupuesto y línea base de costos", "1.1.2", {"JC": "A", "DH": "C", "MA": "I", "EC": "C", "MR": "R", "PA": "I"}),
    ("Plan y matriz de riesgos", "1.1.2", {"JC": "A", "DH": "C", "MA": "C", "EC": "R", "MR": "C", "PA": "I"}),
    ("Tablero y seguimiento diario", "1.1.3", {"JC": "I", "DH": "A/R", "MA": "R", "EC": "R", "MR": "R", "PA": "I"}),
    ("Informes de avance plan vs. real", "1.1.3", {"JC": "A", "DH": "R", "MA": "C", "EC": "C", "MR": "C", "PA": "I"}),
    ("Control integrado de cambios (CCB)", "1.1.3", {"JC": "A", "DH": "R", "MA": "C", "EC": "R", "MR": "C", "PA": "I"}),
    ("Seguimiento de riesgos y acciones correctivas", "1.1.3", {"JC": "A", "DH": "C", "MA": "C", "EC": "R", "MR": "C", "PA": "I"}),
    ("Control de costos (EVM)", "1.1.3", {"JC": "A", "DH": "C", "MA": "I", "EC": "I", "MR": "R", "PA": "I"}),
    ("Arquitectura y modelo de datos", "1.2", {"JC": "C", "DH": "C", "MA": "A/R", "EC": "C", "MR": "C", "PA": "--"}),
    ("Backend (7 apps Django)", "1.3", {"JC": "R", "DH": "C", "MA": "A/R", "EC": "R", "MR": "R", "PA": "--"}),
    ("Frontend (Vue 3)", "1.4", {"JC": "R", "DH": "A/R", "MA": "R", "EC": "R", "MR": "C", "PA": "--"}),
    ("Integración de IA conversacional", "1.5", {"JC": "C", "DH": "C", "MA": "C", "EC": "A/R", "MR": "C", "PA": "--"}),
    ("Pruebas y despliegue", "1.6.1-2", {"JC": "I", "DH": "C", "MA": "C", "EC": "C", "MR": "A/R", "PA": "--"}),
    ("Documentación técnica y de usuario", "1.6.3", {"JC": "C", "DH": "R", "MA": "A/R", "EC": "R", "MR": "R", "PA": "I"}),
    ("Acta de aceptación", "1.1.4", {"JC": "A/R", "DH": "C", "MA": "C", "EC": "C", "MR": "C", "PA": "C"}),
    ("Informe de cierre y lecciones aprendidas", "1.1.4", {"JC": "A", "DH": "C", "MA": "C", "EC": "C", "MR": "R", "PA": "I"}),
    ("Propuesta de artículo", "1.7.1", {"JC": "R", "DH": "R", "MA": "A/R", "EC": "R", "MR": "R", "PA": "C"}),
    ("Diapositivas y sustentación", "1.7.2", {"JC": "R", "DH": "A/R", "MA": "R", "EC": "R", "MR": "R", "PA": "I"}),
]
COL = {"A/R": "cdazul!45", "A": "cdazul!30", "R": "cdacento!35", "C": "cdamarillo!35", "I": "cdgris", "--": "white"}
filas = []
for nom, edt, m in RACI:
    celdas = " & ".join(rf"\cellcolor{{{COL[m[k]]}}}{m[k]}" for k in ORDEN + ["PA"])
    filas.append(rf"{esc(nom)} & {edt} & {celdas}\\ \hline")
w("raci.tex", r"""\begin{longtable}{@{}p{6.2cm} c c c c c c c@{}}
\caption{Matriz RACI por entregable (R = responsable, A = aprueba/rinde cuentas, C = consultado, I = informado)}\label{tab:raci}\\
\rowcolor{cdazul}\textcolor{white}{\textbf{Entregable / paquete}} & \textcolor{white}{\textbf{EDT}} & \textcolor{white}{\textbf{JC}} & \textcolor{white}{\textbf{DH}} & \textcolor{white}{\textbf{MA}} & \textcolor{white}{\textbf{EC}} & \textcolor{white}{\textbf{MR}} & \textcolor{white}{\textbf{Patr.}}\\ \hline
\endfirsthead
\rowcolor{cdazul}\textcolor{white}{\textbf{Entregable / paquete}} & \textcolor{white}{\textbf{EDT}} & \textcolor{white}{\textbf{JC}} & \textcolor{white}{\textbf{DH}} & \textcolor{white}{\textbf{MA}} & \textcolor{white}{\textbf{EC}} & \textcolor{white}{\textbf{MR}} & \textcolor{white}{\textbf{Patr.}}\\ \hline
\endhead
""" + "\n".join(filas) + "\n\\end{longtable}\n")
# chequeo: cada fila tiene exactamente un A
for nom, edt, m in RACI:
    assert sum(1 for v in m.values() if "A" in v) == 1, nom
print("EDT y RACI generados")

# ---------------------------------------------------------------------------
# Diagrama de Gantt plan vs. real (pgfgantt)
# ---------------------------------------------------------------------------
CRITICAS = {"US01", "US07", "US08", "US11", "US13", "US14", "US18", "US19"}
plan_ini = {s[0]: d(s[2]) for s in SPRINTS_PLAN}
plan_fin = {s[0]: d(s[3]) for s in SPRINTS_PLAN}
real_ini = {s[0]: d(s[1]) for s in SPRINTS_REAL}


def iso(x):
    return x.isoformat()


g = [r"\begin{ganttchart}[hgrid style/.style={draw=black!8},vgrid={*6{draw=none},*1{draw=black!12}},",
     r" time slot format=isodate, x unit=0.36cm, y unit chart=0.46cm, y unit title=0.55cm,",
     r" title/.style={fill=cdazul,draw=white}, title label font=\scriptsize\color{white}\bfseries,",
     r" bar label font=\scriptsize, group label font=\scriptsize\bfseries, milestone label font=\scriptsize\bfseries\color{cdazul},",
     r" group/.append style={fill=cdazul}, group height=.25, group peaks height=.15,",
     r" milestone/.append style={fill=cdacento,draw=cdacento!60!black}, milestone height=.55,",
     r" link/.style={->,thick,cdrojo!70},today=2026-02-08, today rule/.style={draw=cdrojo,dashed,thick}, today label={\tiny\color{cdrojo} fin línea base}, today label node/.append style={anchor=north west}",
     r"]{2026-01-01}{2026-02-28}",
     r"\gantttitle{Enero 2026}{31} \gantttitle{Febrero 2026}{28} \\",
     r"\gantttitle{S0}{6} \gantttitle{S1}{5} \gantttitle{S2}{7} \gantttitle{S3}{7} \gantttitle{S4}{7} \gantttitle{S5}{7} \gantttitle{S6*}{7} \gantttitle{S7*}{7} \gantttitle{S8*}{5} \gantttitle{}{1} \\",
     r"\ganttgroup{Inicio y planificación (S0)}{2026-01-01}{2026-01-06} \\",
     r"\ganttbar[bar/.append style={fill=cdazul!35}]{G01--G09 Acta, alcance, plan}{2026-01-01}{2026-01-06} \\",
     r"\ganttmilestone{H1 Acta aprobada}{2026-01-06} \\"]
for sid, titulo in [("S1", "S1 Base"), ("S2", "S2 Simulación IA"), ("S3", "S3 3D, despliegue y quiz"),
                    ("S4", "S4 Logros y costos"), ("S5", "S5 Pruebas y release")]:
    g.append(rf"\ganttgroup{{{titulo}}}{{{iso(plan_ini[sid])}}}{{{iso(plan_fin[sid])}}} \\")
    for b in BACKLOG:
        if b[5] != sid:
            continue
        fr = d(b[9])
        if fr > d("2026-02-08"):
            ri = real_ini[sprint_de_fecha(fr)]
        else:
            ri = min(plan_ini[sid], fr)
        crit = b[0] in CRITICAS
        colp = "cdrojo!25" if crit else "cdazul!25"
        colr = "cdrojo!85" if crit else "cdacento"
        g.append(rf"\ganttbar[bar/.append style={{fill={colp},draw=black!40}},bar top shift=.08,bar height=.42]{{{b[0]} {('(RC) ' if crit else '')}}}{{{iso(plan_ini[sid])}}}{{{iso(plan_fin[sid])}}}"
                 rf"\ganttbar[bar/.append style={{fill={colr},draw=none}},bar top shift=.55,bar height=.3]{{}}{{{iso(ri)}}}{{{iso(fr)}}} \\")
    if sid == "S2":
        g.append(r"\ganttmilestone{H2 Simulación IA (plan)}{2026-01-18} \\")
    if sid == "S3":
        g.append(r"\ganttmilestone{H3 MVP desplegado (plan)}{2026-01-25}\ganttmilestone[milestone/.append style={fill=cdnaranja}]{}{2026-01-20} \\")
g.append(r"\ganttmilestone{H4 Release v1.0 (plan / real)}{2026-02-08}\ganttmilestone[milestone/.append style={fill=cdnaranja}]{}{2026-02-27} \\")
g.append(r"\ganttbar[bar/.append style={fill=cdamarillo!60}]{Seguimiento y control (G10--G14)}{2026-01-07}{2026-02-27}")
g.append(r"\end{ganttchart}")
w("gantt.tex", "\n".join(g) + "\n")
print("Gantt generado")

# ---------------------------------------------------------------------------
# KPIs por corte para los informes de avance (\KPI{S1})
# ---------------------------------------------------------------------------
hr_map = {s[0]: s[3] for s in SPRINTS_REAL}
hp_map = {s[0]: s[4] for s in SPRINTS_PLAN}
out = ["% KPIs por corte. Uso: \\KPI{S3}"]
prev_real = 0
prev_plan = 0
for e in EVM:
    et = e["et"]
    vel_r = e["real_total"] - prev_real
    vel_p = e["pv_sp"] - prev_plan
    prev_real, prev_plan = e["real_total"], e["pv_sp"]
    spi = f"{e['spi']:.2f}" if e["spi"] else "--"
    cpi = f"{e['cpi']:.2f}" if e["cpi"] else "--"
    sem_s = "cdverde" if e["spi"] and e["spi"] >= 0.95 else ("cdamarillo" if e["spi"] and e["spi"] >= 0.8 else "cdrojo")
    sem_c = "cdverde" if e["cpi"] >= 0.95 else ("cdamarillo" if e["cpi"] >= 0.9 else "cdrojo")
    t = (r"\begin{tabular}{@{}l r l r@{}}\toprule "
         rf"SP del sprint (plan / real) & {vel_p} / {vel_r} & Horas del sprint (plan / real) & {hp_map.get(et, 0)} / {hr_map.get(et, 0)}\\ "
         rf"SP acumulados base (PV / EV) & {e['pv_sp']} / {e['ev_sp']} & Avance base & {e['ev_sp']/SP_BASE*100:.0f}\,\%\\ "
         rf"PV / EV / AC (S/) & {num(e['pv'],0)} / {num(e['ev'],0)} / {num(e['ac'],0)} & SV / CV (S/) & {num(e['sv'],0)} / {num(e['cv'],0)}\\ "
         rf"\textbf{{SPI}} & \colorbox{{{sem_s}!35}}{{\textbf{{{spi}}}}} & \textbf{{CPI}} & \colorbox{{{sem_c}!35}}{{\textbf{{{cpi}}}}}\\ \bottomrule\end{{tabular}}")
    out.append(rf"\expandafter\def\csname kpi{et}\endcsname{{{t}}}")
out.append(r"\newcommand{\KPI}[1]{{\small\csname kpi#1\endcsname}}")
w("kpis.tex", "\n".join(out) + "\n")
print("KPIs generados")

# ---------------------------------------------------------------------------
# Matriz de trazabilidad: HU -> EDT -> rama/PR -> código -> aceptación -> cierre
# ---------------------------------------------------------------------------
CODIGO = {
    "US01": "apps/cyberUser (auth\\_backend.py), LoginPage.vue, RegisterPage.vue",
    "US02": "apps/cyberUser, ProfilePage.vue, ProfileSetupPage.vue, country.service.ts",
    "US03": "apps/onboarding, OnboardingPage.vue, ResultsPage.vue, Question*.vue",
    "US04": "apps/progression (UserProgress, ProgressionLevel, CreditTransaction)",
    "US05": "apps/pets (Pet, PetState, UserPet)",
    "US06": "apps/minigames (Minigame, SwipeQuestion, MinigameSession)",
    "US07": "apps/simulation/views.py (cliente LLM), settings.py",
    "US08": "apps/simulation (GameSession, ChatMessage), SimulationPage.vue",
    "US09": "DashboardPage.vue, HistoryModePage.vue, components/history",
    "US10": "ShopPage.vue, ChallengesPage.vue, components/shop, cosmetic.service.ts",
    "US11": "apps/simulation (SensitivePattern, lógica de vidas)",
    "US12": "PetViewer.vue (three.js), pet.service.ts",
    "US13": "Procfile, backend/Dockerfile, api.config.ts, render.yaml",
    "US14": "apps/quiz, pages/quiz (QuizListPage, QuizDetailPage), quiz.service.ts",
    "US15": "apps/progression/services.py (AchievementService), AchievementsPage.vue",
    "US16": "apps/simulation/views.py (MAX\\_USER\\_MESSAGES, MAX\\_ATTEMPTS)",
    "US17": "apps/progression (CreditTransaction), apps/simulation",
    "US18": "tests\\_chat.py, tests\\_llm\\_flow.py, apps/quiz/tests.py",
    "US19": "README.md, INTEGRATION\\_DOCS.md, /swagger/",
    "US20": "App.vue (transiciones), tour guiado, style.css",
    "US21": "audio.service.ts, tts.service.ts, AudioControls.vue",
}
ramas_por_hu = {}
for pr in PRS:
    for hu in PR_HU[pr[2]].split(", "):
        if hu.startswith("US"):
            ramas_por_hu.setdefault(hu, []).append(f"\\#{pr[0]}")
filas = []
for b in BACKLOG:
    prs = ", ".join(ramas_por_hu.get(b[0], ["--"]))
    filas.append(rf"{b[0]} & {b[7]} & {prs} & \scriptsize {CODIGO[b[0]]} & {f(d(b[9]))} & \si{{}} & \si{{}}\\ \hline")
w("trazabilidad.tex", r"""\begin{longtable}{@{}c c >{\raggedright\arraybackslash}p{2.0cm} >{\raggedright\arraybackslash}p{6.4cm} c c c@{}}
\caption{Matriz de trazabilidad: alcance $\rightarrow$ producto $\rightarrow$ aceptación $\rightarrow$ cierre}\label{tab:traza}\\
\rowcolor{cdazul}\textcolor{white}{\textbf{HU}} & \textcolor{white}{\textbf{EDT}} & \textcolor{white}{\textbf{PR}} & \textcolor{white}{\textbf{Código / artefacto}} & \textcolor{white}{\textbf{Integrado}} & \textcolor{white}{\textbf{Acept.}} & \textcolor{white}{\textbf{Cierre}}\\ \hline
\endfirsthead
\rowcolor{cdazul}\textcolor{white}{\textbf{HU}} & \textcolor{white}{\textbf{EDT}} & \textcolor{white}{\textbf{PR}} & \textcolor{white}{\textbf{Código / artefacto}} & \textcolor{white}{\textbf{Integrado}} & \textcolor{white}{\textbf{Acept.}} & \textcolor{white}{\textbf{Cierre}}\\ \hline
\endhead
""" + "\n".join(filas) + "\n\\end{longtable}\n")

# Acta de aceptación: por historia con criterio
filas = []
for b in BACKLOG:
    filas.append(rf"{b[0]} & {esc(b[8])} & {EQUIPO[b[6]][0].split(',')[0]} & {f(d(b[9]))} & \si{{}} Conforme\\ \hline")
w("aceptacion_hu.tex", r"""\begin{longtable}{@{}c >{\raggedright\arraybackslash}p{7.6cm} l c l@{}}
\caption{Verificación de historias de usuario frente a su criterio de aceptación}\label{tab:acepthu}\\
\rowcolor{cdazul}\textcolor{white}{\textbf{HU}} & \textcolor{white}{\textbf{Criterio de aceptación verificado}} & \textcolor{white}{\textbf{Resp.}} & \textcolor{white}{\textbf{Fecha}} & \textcolor{white}{\textbf{Resultado}}\\ \hline
\endfirsthead
\rowcolor{cdazul}\textcolor{white}{\textbf{HU}} & \textcolor{white}{\textbf{Criterio de aceptación verificado}} & \textcolor{white}{\textbf{Resp.}} & \textcolor{white}{\textbf{Fecha}} & \textcolor{white}{\textbf{Resultado}}\\ \hline
\endhead
""" + "\n".join(filas) + "\n\\end{longtable}\n")
print("Trazabilidad generada")
