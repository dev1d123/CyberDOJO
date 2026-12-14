# Entrega del Trabajo Final — CyberDOJO

**Curso:** Gestión de Proyectos de Software, EPIS – FIPS – UNSA
**Docente:** Silva Fernández, Jesús Martín
**Proyecto:** CyberDOJO, plataforma gamificada con IA conversacional para la educación en ciberseguridad de niños de 6 a 12 años
**Enfoque de gestión:** híbrido (planificación predictiva PMBOK + ejecución Scrum, con valor ganado)

| Cód. | Integrante | Rol |
|---|---|---|
| JC | Chura Acabana, Julio Rubén | Director del proyecto / Product Owner |
| DH | Huamani Ollachica, David Alfredo | Scrum Master / Líder de Frontend |
| MA | Alvarez Choque, Miguel Ángel | Líder de Backend / Arquitecto |
| EC | Cuno Salazar, Eduardo Joel | Responsable de IA, Riesgos y Cambios |
| MR | Ramirez Ccahuana, Max Edu | Responsable de QA, DevOps y Costos |

---

## Índice de entregables y mapeo a la rúbrica

| Criterio de la rúbrica | Código | Entregable | Archivo |
|---|---|---|---|
| **P1 Caso, valor y viabilidad (2 pts)** | CD-01 | Acta de constitución y caso de negocio (problema, usuarios, interesados, propuesta de valor, beneficios) | `01-inicio-y-viabilidad/acta-constitucion.pdf` |
| | CD-02 | Validación de necesidad y usuarios (hipótesis, encuesta, entrevista, usabilidad, consentimiento) | `01-inicio-y-viabilidad/validacion-usuarios/plan-validacion-usuarios.pdf` + `tabulacion-validacion.xlsx` |
| | CD-03 | Estudio de viabilidad técnica, operativa, legal, económica (VAN/TIR, sensibilidad) y de emprendimiento | `01-inicio-y-viabilidad/estudio-viabilidad.pdf` |
| **P2 Planificación (2 pts)** | CD-04 | Enunciado del alcance, EDT y product backlog | `02-planificacion/alcance-edt-backlog.pdf` + `product-backlog.xlsx` |
| | CD-05 | Cronograma integrado: sprints, hitos, dependencias, ruta crítica, Gantt | `02-planificacion/cronograma.pdf` |
| | CD-06 | Plan de recursos, organigrama y matriz RACI | `02-planificacion/recursos-raci.pdf` |
| | CD-07 | Presupuesto con reservas y curva S | `02-planificacion/presupuesto.pdf` + `presupuesto.xlsx` |
| | CD-08 | Plan y matriz de riesgos | `02-planificacion/plan-riesgos.pdf` + `matriz-riesgos.xlsx` |
| **P3 Ejecución y control (1 pt)** | CD-09 | Tablero Scrum/Kanban con estados por sprint y PR trazados | `03-ejecucion-y-control/evidencias-tablero/` |
| | CD-10 | Informes de avance por sprint: SPI, CPI, burndown, burnup, velocidad | `03-ejecucion-y-control/informes-avance-plan-real/informes-avance.pdf` |
| | CD-11 | Registro de control de cambios | `03-ejecucion-y-control/registro-cambios.pdf` + `registro-cambios.xlsx` |
| | CD-12 | Seguimiento de riesgos y acciones correctivas | `03-ejecucion-y-control/seguimiento-riesgos-acciones-correctivas.pdf` |
| **P4 Artículo (2 pts)** | CD-16 | Propuesta de artículo (formato IEEE) | `04-articulo/propuesta-articulo.pdf` |
| **P5 Producto y cierre (1 pt)** | — | Código fuente, enlaces y reproducción | `05-producto-y-cierre/codigo-fuente-o-enlace-repo.md` |
| | CD-13 | Documentación técnica y de usuario | `05-producto-y-cierre/documentacion-tecnica-usuario.pdf` |
| | CD-14 | Acta de aceptación de entregables | `05-producto-y-cierre/acta-aceptacion.pdf` |
| | CD-15 | Informe de cierre con trazabilidad y lecciones aprendidas | `05-producto-y-cierre/informe-cierre.pdf` |
| **P6 Contribución personal (4 pts)** | CD-18 | Matriz de contribución individual (fichas por integrante) | `06-sustentacion-y-aportes/matriz-contribucion-individual.pdf` |
| **P7 Dominio y aplicación (4 pts)** | CD-19 | Guion de defensa con indicadores y preguntas previstas | `06-sustentacion-y-aportes/guion-defensa.pdf` |
| **P8 Sustentación (4 pts)** | CD-17 | Diapositivas (27 láminas, bloques por expositor) | `06-sustentacion-y-aportes/diapositivas-sustentacion.pdf` |

## Indicadores clave (los mismos en todos los documentos)

| Indicador | Valor |
|---|---|
| Alcance entregado | 154 SP (146 de la línea base + 8 de CR-05), 21 historias, 100 % |
| Release v1.0 | 27/02/2026 frente a 08/02/2026 (+19 días) |
| SPI mínimo / final | 0.64 (S5) / 1.00 |
| CPI final | 0.94 (AC S/ 14,584.83 frente a BAC S/ 13,677.08; sobrecosto cubierto por la reserva de contingencia) |
| Horas | 520 reales frente a 480 planificadas (+8.3 %) |
| Riesgos | 12 identificados, 6 materializados; exposición 142 → 65 |
| Cambios | 10 solicitudes: 8 aprobadas, 1 diferida, 1 rechazada |

---

## Pendientes antes de entregar

1. **Resultados de validación de campo (CD-02):** aplicar la encuesta, las entrevistas y la prueba de usabilidad, llenar `tabulacion-validacion.xlsx` y completar la tabla de resultados del PDF. Solo con datos realmente recolectados.
2. **Firmas:** imprimir y firmar el acta de constitución, el acta de aceptación, el informe de cierre y la matriz de contribución.
3. **Seguridad (AC-08):** `PROYECTO_DESCRIPCION.md` en la raíz del repositorio contiene credenciales reales de Cloudinary (líneas 782–784). Hay que rotarlas en Cloudinary y reemplazarlas por marcadores antes de presentar.
4. **Tablero en vivo (opcional):** importar `03-ejecucion-y-control/evidencias-tablero/tablero-cyberdojo.csv` en GitHub Projects o Trello y adjuntar capturas.
5. **Revisión del equipo:** cada integrante revisa su ficha en CD-18 y su bloque del guion CD-19, y ajusta horas o asignaciones si algo no coincide con lo que hizo.

## Cómo regenerar los documentos

Todas las cifras (backlog, EDT, presupuesto, EVM, riesgos, cambios, RACI, Gantt) salen de una fuente única: `comun/generar_datos.py`. Si cambias un dato ahí, se actualizan todas las tablas, gráficos y hojas de cálculo.

```bash
# Requisitos: Python 3 + openpyxl, distribución LaTeX (MiKTeX o TeX Live)
bash compilar.sh                       # regenera los datos y compila todos los PDF
bash compilar.sh 02-planificacion/presupuesto.tex   # compila uno solo
```

Estructura de las fuentes: `comun/preambulo.tex` (estilo y portada), `comun/datos.tex` (macros generadas), `comun/tablas/*.tex` (tablas y gráficos generados) y un `.tex` por documento junto a su PDF.
