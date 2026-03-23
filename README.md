# Ejercicio 2 – API Conversor de Temperaturas

## Descripción
API REST desarrollada con Flask que convierte temperaturas entre Celsius y Fahrenheit.

## Requisitos
- Python 3.8 o superior
- Flask

## Instalación

### 1. Crear entorno virtual
```bash
python -m venv venv
```

### 2. Activar entorno virtual

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / Mac:**
```bash
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

## Ejecución
```bash
python app.py
```
El servidor correrá en: `http://127.0.0.1:5000`

---

## Endpoint disponible

### POST `/convertir-temperatura`

Convierte una temperatura entre Celsius y Fahrenheit.

**Body (JSON):**
```json
{
  "valor": 100,
  "escala": "C"
}
```
- `valor`: número entero o decimal.
- `escala`: `"C"` para Celsius → Fahrenheit, `"F"` para Fahrenheit → Celsius.

---

**Ejemplo 1 – Celsius a Fahrenheit:**

Request:
```json
{ "valor": 100, "escala": "C" }
```
Respuesta (200):
```json
{
  "valor_original": 100,
  "escala_origen": "Celsius",
  "valor_convertido": 212.0,
  "escala_destino": "Fahrenheit",
  "mensaje": "100°C equivale a 212.0°F"
}
```

---

**Ejemplo 2 – Fahrenheit a Celsius:**

Request:
```json
{ "valor": 32, "escala": "F" }
```
Respuesta (200):
```json
{
  "valor_original": 32,
  "escala_origen": "Fahrenheit",
  "valor_convertido": 0.0,
  "escala_destino": "Celsius",
  "mensaje": "32°F equivale a 0.0°C"
}
```

---

## Fórmulas utilizadas

| Conversión | Fórmula |
|---|---|
| Celsius → Fahrenheit | `°F = (°C × 9/5) + 32` |
| Fahrenheit → Celsius | `°C = (°F − 32) × 5/9` |

---

## Prueba con Postman

1. Método: `POST`
2. URL: `http://127.0.0.1:5000/convertir-temperatura`
3. Body → raw → JSON:
```json
{
  "valor": 25,
  "escala": "C"
}
```
![Prueba POST](img/POST.png)

