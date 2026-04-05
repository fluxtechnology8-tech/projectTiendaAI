import json
from typing import Any, Dict, Optional
from app.config import ai_client, settings
from app.database import get_db_schema, execute_query


def chat_with_ai(user_message: str, context: Optional[str] = None) -> Dict[str, Any]:
    if ai_client is None:
        return {
            "action": "info",
            "sql": None,
            "response": (
                "Configura una API key valida en backend/.env para habilitar el chat IA. "
                "Puedes usar OPENAI_API_KEY con OpenAI o una clave compatible junto con OPENAI_BASE_URL."
            ),
            "data_format": "text",
        }

    schema = get_db_schema()

    system_prompt = f"""Eres un asistente experto en SQL y análisis de datos para un sistema de gestión empresarial.

ESQUEMA DE BASE DE DATOS:
{schema}

CAPACIDADES:
1. Generar consultas SQL para reportes y análisis
2. Crear, actualizar o eliminar registros
3. Generar insights y recomendaciones
4. Crear reportes en formato tabla o JSON

INSTRUCCIONES:
- Cuando el usuario pida información, genera una consulta SQL SELECT
- Cuando pida crear/actualizar/eliminar, genera INSERT/UPDATE/DELETE
- Siempre responde en JSON con esta estructura:
{{
  "action": "query|insert|update|delete|report|info",
  "sql": "la consulta SQL generada (o null si no aplica)",
  "response": "respuesta en lenguaje natural",
  "data_format": "table|json|text",
  "chart_type": "bar|line|pie|null" (si aplica visualización)
}}

EJEMPLOS:
- "Muestra los productos con stock bajo" -> SELECT con WHERE stock < 10
- "Crea un producto X" -> INSERT INTO productos
- "Reporte de ventas del mes" -> SELECT con agregaciones
- "Productos más vendidos" -> SELECT con JOIN y GROUP BY

Responde SOLO con JSON válido, sin markdown ni explicaciones adicionales."""

    try:
        response = ai_client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            temperature=0.3,
        )

        ai_response = response.choices[0].message.content

        try:
            result = json.loads(ai_response)
        except:
            start = ai_response.find("{")
            end = ai_response.rfind("}") + 1
            if start != -1 and end > start:
                result = json.loads(ai_response[start:end])
            else:
                result = {
                    "action": "info",
                    "sql": None,
                    "response": ai_response,
                    "data_format": "text",
                }

        if result.get("sql"):
            try:
                data = execute_query(result["sql"])
                result["data"] = data
                result["rows_count"] = len(data)
            except Exception as e:
                result["error"] = str(e)
                result["data"] = []

        return result

    except Exception as e:
        return {
            "action": "error",
            "response": f"Error al procesar: {str(e)}",
            "data_format": "text",
        }