## Flujo del análisis SAST con CodeQL

```mermaid
flowchart TD
    A["1. Crear repo en GitHub y clonar en VS Code"] --> B["2. Agregar app.py vulnerable y .github/workflows/codeql.yml"]
    B --> C["3. Commit y push a la rama main"]
    C --> D["4. GitHub Actions ejecuta CodeQL (Python)"]
    D --> E{"¿Hay alertas de seguridad?"}
    E -- "Sí (3 Open)" --> F["5. Revisar hallazgos en Code scanning<br/>• Command Injection (Critical)<br/>• SQL Injection (High)<br/>• Flask Debug Mode (High)"]
    F --> G["6. Remediar app.py en VS Code<br/>• ipaddress + lista + shell=False<br/>• Consulta parametrizada (?)<br/>• debug=False"]
    G --> H["7. Commit y push de app.py corregido"]
    H --> D
    E -- "No (0 Open / 3 Closed)" --> I["8. Validación exitosa y evidencia lista"]
```
