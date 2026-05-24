# SaludDev CO — Orquestador Agéntico IPS

Sistema de orquestación con 9 agentes de IA (OpenAI gpt-4o-mini) que construye automáticamente un sistema de gestión para IPS privadas en Colombia a partir de un brief en lenguaje natural.

---

## Requisitos

- Python 3.7 o superior
- Conexión a internet
- API Key de OpenAI (con créditos disponibles)

---

## Cómo ejecutar

```bash
cd Desktop
python server.py
```

Abre el navegador en: **http://localhost:8080**

---

## Uso

1. Ingresa tu **API Key de OpenAI** (`sk-...`) en el campo de la barra lateral
2. Escribe el **brief del proyecto** en lenguaje natural
   - Ejemplo: *"Necesito un sistema para gestionar pacientes, médicos, citas y facturación para mi IPS privada en Manizales. Tenemos 5 médicos, 2 recepcionistas y un administrador..."*
3. Presiona **Ejecutar agentes**
4. Los 9 agentes se ejecutan en secuencia y construyen el sistema completo

---

## Agentes del sistema

| # | Agente | Entregable |
|---|--------|------------|
| 1 | 🔍 Analista | Documento de problema y alcance |
| 2 | 📋 Product Owner | 8 historias de usuario en Gherkin |
| 3 | 🏗️ Arquitecto | Diseño técnico y stack |
| 4 | 🗄️ Base de Datos | Esquema SQL + datos semilla |
| 5 | ⚙️ Backend | Lógica de negocio y pseudocódigo |
| 6 | 🎨 Frontend | Especificación de interfaz |
| 7 | 🧪 QA | Plan de pruebas y casos de prueba |
| 8 | 📄 Documentador | Manual técnico y de usuario |
| 9 | 🔎 Auditor | Informe final de calidad |

---

## Módulos del sistema IPS (panel derecho)

Una vez el agente de Base de Datos finaliza, se activa el sistema IPS funcional con SQLite en memoria:

- **Dashboard** — KPIs: pacientes, médicos activos, citas programadas, ingresos
- **Pacientes** — Registro y gestión de pacientes con EPS colombianas
- **Médicos** — Gestión de médicos y especialidades
- **Citas** — Agendamiento de citas médicas
- **Facturación** — Control de pagos y estados de facturas

---

## Arquitectura

```
Navegador
   └── http://localhost:8080
           └── server.py (proxy Python)
                   └── api.openai.com (OpenAI gpt-4o-mini)
```

El servidor Python actúa como proxy para evitar restricciones CORS del navegador.

---

## Costos estimados (gpt-4o-mini)

| Concepto | Precio |
|----------|--------|
| Tokens de entrada | $0.150 / 1M tokens |
| Tokens de salida | $0.600 / 1M tokens |
| Ejecución completa (9 agentes) | ~$0.01 – $0.05 USD |

---

## Estructura de archivos

```
Desktop/
├── SaludDev_OpenAI_IPS.html   # Aplicación principal
├── server.py                   # Servidor proxy Python
└── README.md                   # Este archivo
```

---

## Cumplimiento normativo

El sistema incluye consideraciones para:
- **Ley 1581 de 2012** — Protección de datos personales (Colombia)
- **Resolución 1995 de 1999** — Historia clínica
- **RETHUS** — Registro del Talento Humano en Salud
