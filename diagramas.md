# Diagramas (código Mermaid)

Pega cada bloque en https://mermaid.live o en draw.io (Organizar > Insertar > Avanzado > Mermaid), y exporta como PNG a esta carpeta.

## 1. Casos de uso
```mermaid
flowchart LR
    U([Usuario]) --> C1(Registrar persona)
    U --> C2(Ver historial)
    U --> C3(Ver estadísticas del grupo)
    U --> C4(Salir)
    C1 -.incluye.-> C5(Calcular IMC)
    C5 -.incluye.-> C6(Clasificar y recomendar)
```

## 2. Diagrama de flujo
```mermaid
flowchart TD
    A([Inicio]) --> B[Cargar datos]
    B --> C[Mostrar menú]
    C --> D{¿Opción?}
    D -->|1| E[Pedir nombre, edad, peso, talla]
    E --> F{¿Datos válidos?}
    F -->|No| E
    F -->|Sí| G[Calcular IMC y clasificar]
    G --> H[Guardar y mostrar resultado]
    H --> C
    D -->|2| I[Mostrar historial] --> C
    D -->|3| J[Mostrar estadísticas] --> C
    D -->|4| K([Fin])
    D -->|Otra| L[Opción no válida] --> C
```

## 3. Arquitectura por capas
```mermaid
flowchart TB
    subgraph Interfaz
        M[main.py - menú y entrada]
    end
    subgraph Logica[Lógica]
        L[logica.py - IMC, clasificación, estadísticas]
    end
    subgraph Datos
        D[datos.py] --> J[(personas.json)]
    end
    M --> L
    M --> D
```
