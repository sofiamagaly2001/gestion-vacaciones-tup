# 🗓️ Sistema de Gestión de Vacaciones — Chatbot Simulador

**Trabajo Práctico Integrador — Organización Empresarial**  
Tecnicatura Universitaria en Programación (TUP) — UTN  
Alumna: Romero, Sofia Magali | Junio 2026

---

## 📋 Descripción

Simulador de chatbot para la gestión de solicitudes de vacaciones del personal, desarrollado en Python. El sistema automatiza un proceso administrativo modelado previamente en BPMN 2.0, garantizando coherencia entre el diseño del proceso y la lógica implementada.

---

## 🚀 Cómo ejecutar

**Requisitos:** Python 3.x instalado.

```bash
python bot_vacaciones.py
```

No requiere instalación de librerías externas.

---

## 📁 Estructura del repositorio

```
├── bot_vacaciones.py       # Simulador principal del chatbot
├── BD_Vacaciones.xlsx      # Base de datos simulada (3 hojas)
├── AS-IS_drawio.png        # Diagrama BPMN — proceso actual
├── TO-BE_drawio.png        # Diagrama BPMN — proceso automatizado
└── README.md               # Este archivo
```

---

## ⚙️ Funcionalidades

| Opción | Descripción |
|--------|-------------|
| 1. Consultar saldo | Muestra nombre, sector y días disponibles del empleado |
| 2. Solicitar vacaciones | Valida saldo, detecta conflictos y registra la solicitud |
| 3. Ver solicitudes | Lista las solicitudes registradas en la sesión |
| 4. Salir | Finaliza el sistema |

---

## 🔀 Lógica del proceso (Máquina de Estados)

```
ESTADO 1 → Inicio / Menú principal
ESTADO 2 → Identificación del empleado (legajo)
ESTADO 3 → Consulta de saldo de días disponibles
ESTADO 4 → Solicitud de vacaciones
ESTADO 5 → Gateway 1: ¿Tiene días disponibles?
ESTADO 6 → Gateway 2: ¿Hay conflicto con otro empleado del mismo sector?
ESTADO 7 → Confirmación de la solicitud
ESTADO 8 → Actualización de datos
ESTADO 9 → Fin del proceso
```

---

## 🛡️ Validaciones implementadas (Camino Infeliz)

- Legajo vacío o inexistente
- Días solicitados = 0 o negativos
- Días solicitados superan el saldo disponible
- Mes fuera de rango (1-12)
- Día fuera de rango según el mes
- Fecha de fin anterior o igual a fecha de inicio
- Texto ingresado donde se espera número
- Conflicto de fechas con otro empleado del mismo sector
- Opción de menú inválida

---

## 🗃️ Base de datos simulada

El archivo `BD_Vacaciones.xlsx` contiene tres hojas:

- **Empleados** — legajo, nombre, sector, días totales, días usados y días disponibles
- **Solicitudes** — registro de pedidos con estado y motivo de rechazo
- **Calendario de Vacaciones** — control de superposición por sector

> La superposición de fechas se evalúa **solo entre empleados del mismo sector**. Empleados de distintos sectores pueden tener vacaciones en las mismas fechas sin conflicto.

---

## 🛠️ Tecnologías utilizadas

- **Python 3** — lógica del chatbot y validaciones
- **BPMN 2.0** — modelado del proceso (draw.io)
- **Microsoft Excel** — base de datos simulada

---

## 📊 Diagramas BPMN

### AS-IS — Proceso actual
![Diagrama AS-IS](AS-IS_drawio.png)

### TO-BE — Proceso automatizado
![Diagrama TO-BE](TO-BE_drawio.png)
