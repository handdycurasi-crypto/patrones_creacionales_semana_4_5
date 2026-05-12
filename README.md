# Semana 4 y 5 - Patrones Creacionales

## Curso
Lenguajes de Programación Orientada a Objetos II

## Estudiante
Handdy Ronald Curasi Zevallos

## Tema
Patrones creacionales: Singleton, Factory y Builder.

## Descripción
Este repositorio contiene la implementación de tres patrones creacionales trabajados en la Semana 4 y 5.

Los patrones desarrollados son:

- Singleton en C++
- Factory en Python
- Builder en Python

## Archivos

### 1. singleton.cpp
Implementa el patrón Singleton en C++.

Este programa crea una clase `Configuracion` que solo permite tener una única instancia.  
Para comprobarlo, se crean dos punteros usando `obtenerInstancia()` y luego se comparan sus direcciones de memoria.

Compilación:

```bash
g++ singleton.cpp -o singleton
```

Ejecución:

```bash
./singleton
```

Resultado esperado:

```text
Se creo una unica instancia.
```

### 2. factory_transporte.py
Implementa el patrón Factory en Python.

Este programa crea diferentes medios de transporte según el tipo indicado:

- camión
- barco
- avión

Ejecución:

```bash
python factory_transporte.py
```

Resultado esperado:

```text
Entrega por carretera usando camion
Entrega por mar usando barco
Entrega por aire usando avion
```

### 3. builder_combo.py
Implementa el patrón Builder en Python.

Este programa construye un combo de fast food agregando sus partes paso a paso:

- hamburguesa
- bebida
- papas fritas

Ejecución:

```bash
python builder_combo.py
```

Resultado esperado:

```text
Combo de fast food
Hamburguesa: Hamburguesa doble
Bebida: Gaseosa
Papas fritas: Papas grandes
```

## Comparación breve

| Patrón | Función principal | Ejemplo desarrollado |
|---|---|---|
| Singleton | Permite una sola instancia | Configuración global |
| Factory | Crea objetos según una condición | Medios de transporte |
| Builder | Construye objetos paso a paso | Combo de fast food |

## Conclusión
Los patrones creacionales ayudan a ordenar la creación de objetos. Singleton controla que exista una sola instancia, Factory centraliza la creación de objetos y Builder permite construir objetos complejos por partes.
