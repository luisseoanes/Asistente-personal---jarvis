# 📊 Ejemplos de Análisis de Datos con Jarvis

## 🎯 Comandos Disponibles

### 1. Analizar Último CSV Descargado ⭐⭐⭐

**Comandos:**
- "Oye Jarvis, analiza el último CSV descargado"
- "Oye Jarvis, revisa los archivos descargados y analiza el último CSV"
- "Oye Jarvis, analiza el CSV más reciente"
- "Oye Jarvis, analiza el último archivo descargado"

**Cómo funciona:**
- Busca en tu carpeta de Descargas
- Encuentra el CSV más reciente (por fecha de modificación)
- Lo analiza automáticamente
- Muestra estadísticas, columnas, valores nulos, etc.

### 2. Buscar y Analizar CSV Específico

**Comandos:**
- "Oye Jarvis, busca y analiza el CSV de ventas"
- "Oye Jarvis, encuentra y analiza datos de clientes"
- "Oye Jarvis, analiza el CSV que contiene 'machine learning'"

**Cómo funciona:**
- Busca CSVs que contengan el término en el nombre
- Busca en Descargas y directorio actual
- Analiza el más reciente que coincida

### 3. Analizar CSV Específico

**Comandos:**
- "Oye Jarvis, analiza datos.csv"
- "Oye Jarvis, analiza el archivo ventas.csv"
- "Oye Jarvis, analiza mi_datos.csv"

**Cómo funciona:**
- Busca el archivo en el directorio actual
- Lo analiza si lo encuentra

### 4. Listar Archivos de Datos

**Comandos:**
- "Oye Jarvis, lista archivos de datos"
- "Oye Jarvis, muestra CSVs disponibles"
- "Oye Jarvis, qué archivos de datos tengo"

**Cómo funciona:**
- Lista todos los CSVs, Excel, JSON encontrados
- Muestra tamaño y ubicación

### 5. Información de Columna

**Comandos:**
- "Oye Jarvis, información de la columna edad en datos.csv"
- "Oye Jarvis, info de la columna ventas"

**Cómo funciona:**
- Muestra estadísticas de una columna específica
- Tipo de datos, valores únicos, nulos, etc.

## 📝 Ejemplos de Uso Real

### Escenario 1: Descargaste un Dataset
```
Usuario: "Oye Jarvis, analiza el último CSV descargado"
Jarvis: "📥 Analizando último CSV descargado: dataset_ventas.csv

📊 Análisis de dataset_ventas.csv
Forma: 1000 filas, 15 columnas
Columnas: fecha, producto, cantidad, precio, cliente...
..."
```

### Escenario 2: Buscar Dataset Específico
```
Usuario: "Oye Jarvis, busca y analiza el CSV de clientes"
Jarvis: "🔍 Analizando CSV encontrado: clientes_2024.csv

📊 Análisis de clientes_2024.csv
..."
```

### Escenario 3: Ver Qué Datos Tienes
```
Usuario: "Oye Jarvis, lista archivos de datos"
Jarvis: "Archivos de datos encontrados (5):
  1. ventas.csv (2.5 MB)
  2. clientes.csv (1.2 MB)
  ..."
```

## 🎓 Casos de Uso para Estudiantes

### Trabajo con Datasets de Kaggle
1. Descargas un dataset de Kaggle
2. "Oye Jarvis, analiza el último CSV descargado"
3. Jarvis te muestra un resumen rápido
4. Decides si es el dataset correcto

### Análisis Rápido de Datos
1. Tienes múltiples CSVs en Descargas
2. "Oye Jarvis, analiza el último CSV descargado"
3. Obtienes estadísticas básicas sin abrir el archivo

### Exploración de Datos
1. "Oye Jarvis, lista archivos de datos"
2. Ves qué archivos tienes disponibles
3. "Oye Jarvis, analiza ventas.csv"
4. Obtienes análisis detallado

## 🔧 Requisitos

Para usar el análisis automático:
```bash
pip install pandas openpyxl
```

## 💡 Tips

1. **Último descargado**: Perfecto cuando descargas datasets de Kaggle/UCI
2. **Búsqueda por nombre**: Útil cuando tienes muchos archivos
3. **Análisis rápido**: Obtén estadísticas sin abrir Excel/Python
4. **Exploración**: Lista archivos antes de analizar

---

**¡Analiza tus datos con solo tu voz!** 🎤📊

