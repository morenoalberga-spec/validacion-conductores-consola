# Validación de Conductores (Consola)

Este proyecto valida si un conductor está **APTO** o **NO APTO** para conducir desde una aplicación simple de consola en Python.

## Requisitos funcionales

1. Solicitar por consola:
   - Si la licencia está vigente (`si/no`).
   - Si la prueba de alcohol fue negativa (`si/no`).
   - Horas de sueño de las últimas 24 horas.
2. Determinar el estado final:
   - **APTO** si:
     - Licencia vigente = `si`.
     - Prueba de alcohol negativa = `si`.
     - Horas de sueño >= 6.
   - **NO APTO** en cualquier otro caso.
3. Mostrar en pantalla el resultado final y las razones de rechazo (si aplica).
4. Si el usuario no responde exactamente `si` o `no`, el sistema intenta entender variantes comunes (por ejemplo: `sí`, `s`, `yes`, `n`, `falso`, etc.).
5. En la prueba de alcohol también acepta respuestas como `negativa` o `positiva`, además de equivalentes.

## Requisitos no funcionales

1. **Tiempo de respuesta:** el procesamiento del resultado debe completarse en menos de 5 segundos (sin contar el tiempo de escritura del usuario).
2. **Seguridad y robustez de entrada:** validación de datos, manejo de errores y rechazo de valores inválidos (por ejemplo horas negativas o >24).
3. **Usabilidad:** mensajes claros en español.
4. **Portabilidad:** ejecución desde consola con Python 3.10+ sin dependencias externas.
5. **Mantenibilidad:** lógica de negocio separada de la interacción de consola.

## Ejecución

```bash
python3 main.py
```

## Pruebas

```bash
python3 -m unittest discover -s tests -v
```
