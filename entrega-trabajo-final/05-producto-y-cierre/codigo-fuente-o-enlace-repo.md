# Código fuente y aplicación — CyberDOJO

| Recurso | Enlace |
|---|---|
| Repositorio (código fuente, MIT) | https://github.com/dev1d123/CyberDOJO |
| Aplicación en producción (frontend) | https://cyber-dojo-flame.vercel.app |
| API REST (backend) | https://cyberdojo-production.up.railway.app |
| Documentación interactiva de la API | https://cyberdojo-production.up.railway.app/swagger/ |
| Administración (Django Admin) | https://cyberdojo-production.up.railway.app/admin/ |

## Versión entregada

- **Release v1.0:** 27/02/2026 (rama `main`).
- **Cierre:** 14/12/2026 (documentación del proyecto y `render.yaml` de contingencia).

## Reproducir el sistema

Las instrucciones completas están en `documentacion-tecnica-usuario.pdf` (sección 6) y en el `README.md` del repositorio. Resumen:

```bash
git clone https://github.com/dev1d123/CyberDOJO.git
# Backend
cd CyberDOJO/backend/cyberkids
python -m venv venv && venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py populate_countries && python manage.py populate_scenarios
python manage.py seed_initial_data && python manage.py seed_quizzes && python manage.py populate_achievements
python manage.py runserver
# Frontend
cd ../../frontend/cyberKids
npm install && npm run dev
```

## Estructura del repositorio

```
CyberDOJO/
├── backend/            Django 6 + DRF (7 apps: cyberUser, simulation, quiz, onboarding, progression, pets, minigames)
│   ├── Dockerfile
│   └── cyberkids/      settings, urls, manage.py, requirements.txt, Procfile
├── frontend/cyberKids/ Vue 3 + TypeScript + Vite (13 páginas, 11 servicios)
├── render.yaml         despliegue alternativo (CR-08)
├── README.md, INTEGRATION_DOCS.md, PROYECTO_DESCRIPCION.md
└── entrega-trabajo-final/   ← esta carpeta de entregables
```

## Trazabilidad

La matriz que relaciona historia, EDT, pull request, código, aceptación y cierre está en `informe-cierre.pdf` (sección 4).
