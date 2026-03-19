import time
import pytest
from app import autenticar_usuario

# ==============================================================
# PRUEBAS FUNCIONALES (CP-01 a CP-07)
# ==============================================================

def test_cp01_login_exitoso():
    """CP-01: Login con credenciales válidas debe retornar acceso concedido."""
    resultado = autenticar_usuario("admin", "1234")
    assert resultado["success"] == True
    assert resultado["message"] == "Acceso concedido"

def test_cp02_usuario_vacio():
    """CP-02: Usuario vacío debe retornar mensaje de campos requeridos."""
    resultado = autenticar_usuario("", "1234")
    assert resultado["success"] == False
    assert resultado["message"] == "Usuario y contraseña son requeridos"

def test_cp03_contrasena_vacia():
    """CP-03: Contraseña vacía debe retornar mensaje de campos requeridos."""
    resultado = autenticar_usuario("admin", "")
    assert resultado["success"] == False
    assert resultado["message"] == "Usuario y contraseña son requeridos"

def test_cp04_usuario_inexistente():
    """CP-04: Usuario que no existe debe retornar mensaje correspondiente."""
    resultado = autenticar_usuario("pedro", "1234")
    assert resultado["success"] == False
    assert resultado["message"] == "Usuario no existe"

def test_cp05_contrasena_incorrecta():
    """CP-05: Contraseña incorrecta debe retornar mensaje correspondiente."""
    resultado = autenticar_usuario("admin", "9999")
    assert resultado["success"] == False
    assert resultado["message"] == "Contraseña incorrecta"

def test_cp06_tiempo_de_respuesta():
    """CP-06: El tiempo de respuesta debe ser mayor que 0 y razonable (< 500 ms)."""
    resultado = autenticar_usuario("admin", "1234")
    assert resultado["response_time_ms"] > 0
    assert resultado["response_time_ms"] < 500

def test_cp07_estructura_de_salida():
    """CP-07: La respuesta debe contener los campos success, message y response_time_ms."""
    resultado = autenticar_usuario("admin", "1234")
    assert "success" in resultado
    assert "message" in resultado
    assert "response_time_ms" in resultado

# ==============================================================
# PRUEBAS EXPLORATORIAS (EX-01 a EX-07)
# ==============================================================

def test_ex01_ambos_campos_vacios():
    """EX-01: Ambos campos vacíos deben retornar mensaje de campos requeridos."""
    resultado = autenticar_usuario("", "")
    assert resultado["success"] == False
    assert resultado["message"] == "Usuario y contraseña son requeridos"

def test_ex02_usuario_mayusculas():
    """EX-02: Usuario con mayúsculas ('ADMIN') no debe autenticarse (case-sensitive)."""
    resultado = autenticar_usuario("ADMIN", "1234")
    assert resultado["success"] == False
    assert resultado["message"] == "Usuario no existe"

def test_ex03_contrasena_mayusculas():
    """EX-03: Contraseña con mayúsculas ('Admin') no debe autenticarse."""
    resultado = autenticar_usuario("admin", "Admin")
    assert resultado["success"] == False
    assert resultado["message"] == "Contraseña incorrecta"

def test_ex04_usuario_con_espacios():
    """EX-04: Usuario con espacios en blanco (' admin ') no debe autenticarse."""
    resultado = autenticar_usuario(" admin ", "1234")
    assert resultado["success"] == False

def test_ex05_caracteres_especiales():
    """EX-05: Caracteres especiales en usuario no deben autenticarse."""
    resultado = autenticar_usuario("admin'--", "1234")
    assert resultado["success"] == False

def test_ex06_password_espacios_en_blanco():
    """EX-06: Contraseña con solo espacios no debe tratarse como válida."""
    resultado = autenticar_usuario("admin", "   ")
    assert resultado["success"] == False

def test_ex07_usuario_javier_valido():
    """EX-07: El usuario 'javier' con contraseña correcta debe autenticarse."""
    resultado = autenticar_usuario("javier", "python123")
    assert resultado["success"] == True
    assert resultado["message"] == "Acceso concedido"

# ==============================================================
# PRUEBA DE REGRESIÓN
# ==============================================================

def test_regresion_mensaje_acceso_concedido():
    """
    REGRESIÓN: Verifica que el mensaje de acceso exitoso no haya cambiado.
    Si alguien modifica el mensaje en app.py, esta prueba lo detectará.
    Prueba introducida después de detectar que el mensaje fue alterado
    de 'Acceso concedido' a 'Login exitoso' en una versión anterior.
    """
    resultado = autenticar_usuario("admin", "1234")
    assert resultado["message"] == "Acceso concedido", (
        "REGRESIÓN DETECTADA: El mensaje de éxito cambió. "
        f"Se obtuvo: '{resultado['message']}'"
    )

def test_regresion_mensaje_usuario_no_existe():
    """REGRESIÓN: Verifica que el mensaje para usuario inexistente no haya cambiado."""
    resultado = autenticar_usuario("inexistente", "1234")
    assert resultado["message"] == "Usuario no existe"

def test_regresion_mensaje_contrasena_incorrecta():
    """REGRESIÓN: Verifica que el mensaje para contraseña incorrecta no haya cambiado."""
    resultado = autenticar_usuario("admin", "wrongpass")
    assert resultado["message"] == "Contraseña incorrecta"

# ==============================================================
# PRUEBAS DE TIEMPO (medición real con time.perf_counter)
# ==============================================================

def test_tiempo_real_login_exitoso():
    """Mide el tiempo real de ejecución del login exitoso. Debe ser < 500 ms."""
    inicio = time.perf_counter()
    resultado = autenticar_usuario("admin", "1234")
    fin = time.perf_counter()
    tiempo_ms = (fin - inicio) * 1000

    assert resultado["success"] == True
    assert tiempo_ms < 500, f"Tiempo excedido: {tiempo_ms:.2f} ms (máximo 500 ms)"

def test_tiempo_real_usuario_inexistente():
    """Mide el tiempo real para usuario inexistente. Debe ser < 500 ms."""
    inicio = time.perf_counter()
    resultado = autenticar_usuario("pedro", "1234")
    fin = time.perf_counter()
    tiempo_ms = (fin - inicio) * 1000

    assert resultado["success"] == False
    assert tiempo_ms < 500, f"Tiempo excedido: {tiempo_ms:.2f} ms"

def test_tiempo_reportado_por_sistema():
    """Valida el campo response_time_ms que reporta el propio sistema."""
    resultado = autenticar_usuario("admin", "1234")
    assert resultado["response_time_ms"] < 500
    assert resultado["response_time_ms"] > 0
