# Pruebas de Software - Módulo de Autenticación

Actividad: Aplicación de pruebas funcionales, de regresión y exploratorias a un módulo de autenticación.

**Curso:** COMP3500 - Sistemas Operativos
**Universidad Interamericana de Puerto Rico – Recinto de Arecibo**

---

## Descripción

Este proyecto aplica tres tipos de pruebas de software a un módulo de autenticación en Python:

- **Pruebas funcionales de caja negra** (CP-01 a CP-07)
- **Pruebas exploratorias** (EX-01 a EX-07)
- **Pruebas de regresión** (detectan cambios inesperados en mensajes)
- **Pruebas de tiempo** (validan que el sistema responde en < 500 ms)

---

## Estructura del proyecto

```
pruebas_autenticacion/
├── app.py                        # Módulo de autenticación
├── test_app.py                   # Todos los casos de prueba
├── requirements.txt              # Dependencias (pytest)
├── README.md                     # Este archivo
└── .github/
    └── workflows/
        └── pytest.yml            # GitHub Actions workflow
```

---

## Cómo ejecutar las pruebas localmente

```bash
pip install -r requirements.txt
pytest -v
```

---

## Casos de prueba funcionales (CP-01 a CP-07)

| ID    | Escenario             | Entrada         | Resultado esperado                         |
|-------|-----------------------|-----------------|--------------------------------------------|
| CP-01 | Login exitoso         | admin / 1234    | success=True, "Acceso concedido"           |
| CP-02 | Usuario vacío         | "" / 1234       | success=False, "Usuario y contraseña son requeridos" |
| CP-03 | Contraseña vacía      | admin / ""      | success=False, "Usuario y contraseña son requeridos" |
| CP-04 | Usuario inexistente   | pedro / 1234    | success=False, "Usuario no existe"         |
| CP-05 | Contraseña incorrecta | admin / 9999    | success=False, "Contraseña incorrecta"     |
| CP-06 | Tiempo de respuesta   | caso válido     | response_time_ms > 0 y < 500              |
| CP-07 | Estructura de salida  | cualquier       | contiene success, message, response_time_ms |

---

## Pruebas exploratorias (EX-01 a EX-07)

| ID    | Escenario                         | Hallazgo                                    |
|-------|-----------------------------------|---------------------------------------------|
| EX-01 | Ambos campos vacíos               | Retorna mensaje de campos requeridos        |
| EX-02 | Usuario en mayúsculas (ADMIN)     | No autentica — el sistema es case-sensitive |
| EX-03 | Contraseña con mayúsculas (Admin) | No autentica — contraseña incorrecta        |
| EX-04 | Usuario con espacios (" admin ")  | No autentica — espacio no eliminado         |
| EX-05 | Caracteres especiales (admin'--) | No autentica — no hay inyección             |
| EX-06 | Contraseña solo espacios ("   ")  | No autentica — no pasa como vacío           |
| EX-07 | Usuario javier con clave válida   | Autentica correctamente                     |

---

## Demostración de regresión

Para reproducir la regresión intencionalmente, cambiar en `app.py`:

```python
# ANTES (correcto)
return {"success": True, "message": "Acceso concedido", "response_time_ms": 60}

# DESPUÉS (regresión introducida)
return {"success": True, "message": "Login exitoso", "response_time_ms": 60}
```

Al ejecutar `pytest -v`, la prueba `test_regresion_mensaje_acceso_concedido` fallará, indicando exactamente qué cambió.

---

## Automatización con GitHub Actions

El workflow en `.github/workflows/pytest.yml` ejecuta las pruebas automáticamente en cada `push` o `pull_request` a la rama `main`.
