"""
Módulo para análisis automático de datos
Lee y analiza archivos CSV, Excel, etc. automáticamente
"""
import os
import pandas as pd
import json
import platform
from pathlib import Path

class DataAnalyzer:
    """Analizador automático de datos"""
    
    def __init__(self):
        self.project_dir = os.getcwd()
        self.system = platform.system().lower()
        
        # Detectar carpeta de descargas
        self.downloads_dir = self._get_downloads_folder()
    
    def _get_downloads_folder(self):
        """Obtiene la ruta de la carpeta de descargas según el sistema"""
        try:
            if self.system == "windows":
                # Windows: Usar variable de entorno
                downloads = os.path.join(os.path.expanduser("~"), "Downloads")
                if os.path.exists(downloads):
                    return downloads
                # Alternativa: OneDrive Downloads
                onedrive_downloads = os.path.join(os.path.expanduser("~"), "OneDrive", "Downloads")
                if os.path.exists(onedrive_downloads):
                    return onedrive_downloads
            elif self.system == "linux":
                return os.path.join(os.path.expanduser("~"), "Downloads")
            elif self.system == "darwin":  # macOS
                return os.path.join(os.path.expanduser("~"), "Downloads")
        except:
            pass
        return None
    
    def find_latest_csv(self, folder_path=None):
        """
        Encuentra el CSV más reciente en una carpeta
        
        Args:
            folder_path: Ruta de la carpeta (si es None, usa Descargas)
        
        Returns:
            str: Ruta al CSV más reciente o None
        """
        try:
            if folder_path is None:
                folder_path = self.downloads_dir
            
            if not folder_path or not os.path.exists(folder_path):
                return None
            
            csv_files = []
            for file in os.listdir(folder_path):
                if file.lower().endswith('.csv'):
                    file_path = os.path.join(folder_path, file)
                    if os.path.isfile(file_path):
                        # Obtener fecha de modificación
                        mtime = os.path.getmtime(file_path)
                        csv_files.append((file_path, mtime, file))
            
            if not csv_files:
                return None
            
            # Ordenar por fecha de modificación (más reciente primero)
            csv_files.sort(key=lambda x: x[1], reverse=True)
            return csv_files[0][0]  # Devolver ruta del más reciente
            
        except Exception as e:
            print(f"[ERROR] Error buscando CSV: {e}")
            return None
    
    def analyze_latest_csv(self, folder_path=None):
        """
        Analiza el CSV más reciente en una carpeta
        
        Args:
            folder_path: Ruta de la carpeta (si es None, usa Descargas)
        
        Returns:
            str: Resumen del análisis
        """
        try:
            latest_csv = self.find_latest_csv(folder_path)
            
            if not latest_csv:
                folder_name = os.path.basename(folder_path) if folder_path else "Descargas"
                return f"No se encontraron archivos CSV en {folder_name}"
            
            file_name = os.path.basename(latest_csv)
            result = self.analyze_csv(latest_csv)
            return f"📥 Analizando último CSV descargado: {file_name}\n\n{result}"
            
        except Exception as e:
            return f"Error al analizar último CSV: {str(e)}"
    
    def search_and_analyze_csv(self, search_term):
        """
        Busca y analiza un CSV que coincida con un término
        
        Args:
            search_term: Término de búsqueda (ej: "ventas", "datos")
        
        Returns:
            str: Resumen del análisis
        """
        try:
            # Buscar en Descargas y directorio actual
            search_folders = []
            if self.downloads_dir:
                search_folders.append(self.downloads_dir)
            search_folders.append(self.project_dir)
            
            matching_files = []
            for folder in search_folders:
                if not os.path.exists(folder):
                    continue
                
                for file in os.listdir(folder):
                    if file.lower().endswith('.csv') and search_term.lower() in file.lower():
                        file_path = os.path.join(folder, file)
                        if os.path.isfile(file_path):
                            mtime = os.path.getmtime(file_path)
                            matching_files.append((file_path, mtime, file))
            
            if not matching_files:
                return f"No se encontraron CSVs que coincidan con '{search_term}'"
            
            # Ordenar por fecha (más reciente primero)
            matching_files.sort(key=lambda x: x[1], reverse=True)
            latest_match = matching_files[0][0]
            
            file_name = os.path.basename(latest_match)
            result = self.analyze_csv(latest_match)
            return f"🔍 Analizando CSV encontrado: {file_name}\n\n{result}"
            
        except Exception as e:
            return f"Error al buscar CSV: {str(e)}"
    
    def analyze_csv(self, file_path=None):
        """
        Analiza un archivo CSV automáticamente
        
        Args:
            file_path: Ruta al archivo CSV (si es None, busca en directorio actual)
        
        Returns:
            str: Resumen del análisis
        """
        try:
            # Buscar archivo CSV si no se especifica
            if not file_path:
                csv_files = [f for f in os.listdir(self.project_dir) if f.endswith('.csv')]
                if not csv_files:
                    return "No se encontraron archivos CSV en el directorio actual"
                file_path = csv_files[0]  # Usar el primero encontrado
                if len(csv_files) > 1:
                    return f"Múltiples CSVs encontrados. Usando: {file_path}. Especifica el nombre para usar otro."
            
            # Asegurar extensión
            if not file_path.endswith('.csv'):
                file_path += '.csv'
            
            # Buscar archivo
            if not os.path.exists(file_path):
                # Buscar en subdirectorios comunes
                for root, dirs, files in os.walk(self.project_dir):
                    if file_path in files:
                        file_path = os.path.join(root, file_path)
                        break
                else:
                    return f"No se encontró el archivo: {file_path}"
            
            # Leer CSV
            df = pd.read_csv(file_path)
            
            # Generar análisis
            analysis = []
            analysis.append(f"📊 Análisis de {os.path.basename(file_path)}")
            analysis.append(f"Forma: {df.shape[0]} filas, {df.shape[1]} columnas")
            analysis.append(f"Columnas: {', '.join(df.columns[:5].tolist())}")
            if len(df.columns) > 5:
                analysis.append(f"... y {len(df.columns) - 5} más")
            
            # Estadísticas básicas
            numeric_cols = df.select_dtypes(include=['number']).columns
            if len(numeric_cols) > 0:
                analysis.append(f"\nColumnas numéricas: {len(numeric_cols)}")
                analysis.append("Estadísticas básicas:")
                stats = df[numeric_cols].describe()
                # Mostrar solo algunas columnas para no saturar
                for col in numeric_cols[:3]:
                    analysis.append(f"  {col}: media={stats.loc['mean', col]:.2f}, std={stats.loc['std', col]:.2f}")
            
            # Valores nulos
            nulls = df.isnull().sum()
            if nulls.sum() > 0:
                analysis.append(f"\nValores nulos encontrados:")
                for col, count in nulls[nulls > 0].items():
                    analysis.append(f"  {col}: {count} ({count/len(df)*100:.1f}%)")
            else:
                analysis.append("\n✅ No hay valores nulos")
            
            return "\n".join(analysis)
            
        except ImportError:
            return "pandas no está instalado. Instala con: pip install pandas"
        except Exception as e:
            return f"Error al analizar CSV: {str(e)}"
    
    def list_data_files(self):
        """
        Lista archivos de datos en el directorio actual
        
        Returns:
            str: Lista de archivos encontrados
        """
        try:
            data_files = []
            extensions = ['.csv', '.xlsx', '.xls', '.json', '.parquet']
            
            for root, dirs, files in os.walk(self.project_dir):
                # Limitar profundidad
                depth = root[len(self.project_dir):].count(os.sep)
                if depth > 2:  # Máximo 2 niveles
                    continue
                
                for file in files:
                    if any(file.endswith(ext) for ext in extensions):
                        rel_path = os.path.relpath(os.path.join(root, file), self.project_dir)
                        data_files.append(rel_path)
            
            if not data_files:
                return "No se encontraron archivos de datos (CSV, Excel, JSON) en el directorio actual"
            
            result = f"Archivos de datos encontrados ({len(data_files)}):\n"
            for i, file in enumerate(data_files[:10], 1):  # Mostrar primeros 10
                size = os.path.getsize(os.path.join(self.project_dir, file))
                size_mb = size / (1024 * 1024)
                result += f"  {i}. {file} ({size_mb:.2f} MB)\n"
            
            if len(data_files) > 10:
                result += f"  ... y {len(data_files) - 10} más"
            
            return result
            
        except Exception as e:
            return f"Error al listar archivos: {str(e)}"
    
    def get_column_info(self, file_path, column_name):
        """
        Obtiene información sobre una columna específica
        
        Args:
            file_path: Ruta al archivo
            column_name: Nombre de la columna
        
        Returns:
            str: Información de la columna
        """
        try:
            if not file_path.endswith('.csv'):
                file_path += '.csv'
            
            if not os.path.exists(file_path):
                return f"Archivo no encontrado: {file_path}"
            
            df = pd.read_csv(file_path)
            
            if column_name not in df.columns:
                return f"Columna '{column_name}' no encontrada. Columnas disponibles: {', '.join(df.columns[:10].tolist())}"
            
            col = df[column_name]
            info = []
            info.append(f"📊 Información de columna: {column_name}")
            info.append(f"Tipo: {col.dtype}")
            info.append(f"Valores únicos: {col.nunique()}")
            info.append(f"Valores nulos: {col.isnull().sum()} ({col.isnull().sum()/len(col)*100:.1f}%)")
            
            if pd.api.types.is_numeric_dtype(col):
                info.append(f"Min: {col.min()}, Max: {col.max()}")
                info.append(f"Media: {col.mean():.2f}, Mediana: {col.median():.2f}")
            
            return "\n".join(info)
            
        except Exception as e:
            return f"Error: {str(e)}"

