"""
Módulo de ayuda para ciencia de datos
Funcionalidades específicas para estudiantes y profesionales de DS
"""
import subprocess
import os
import platform
import json
import re

# Importar analizador de datos si está disponible
try:
    from jarvis.core.data_analyzer import DataAnalyzer
    DATA_ANALYZER_AVAILABLE = True
except ImportError:
    DATA_ANALYZER_AVAILABLE = False

class DataScienceHelper:
    """Helper para funcionalidades de ciencia de datos"""
    
    def __init__(self):
        self.system = platform.system().lower()
        self.project_dir = os.getcwd()
        
        # Inicializar analizador de datos si está disponible
        if DATA_ANALYZER_AVAILABLE:
            try:
                self.data_analyzer = DataAnalyzer()
            except:
                self.data_analyzer = None
        else:
            self.data_analyzer = None
    
    def execute_python_script(self, script_name):
        """
        Ejecuta un script de Python
        
        Args:
            script_name: Nombre del script (con o sin .py)
        
        Returns:
            str: Mensaje de confirmación
        """
        try:
            # Asegurar extensión .py
            if not script_name.endswith('.py'):
                script_name += '.py'
            
            # Buscar script en directorio actual y subdirectorios comunes
            possible_paths = [
                script_name,
                os.path.join(self.project_dir, script_name),
                os.path.join(self.project_dir, "scripts", script_name),
                os.path.join(self.project_dir, "src", script_name),
            ]
            
            script_path = None
            for path in possible_paths:
                if os.path.exists(path):
                    script_path = path
                    break
            
            if not script_path:
                return f"No se encontró el script: {script_name}"
            
            # Ejecutar script
            result = subprocess.run(
                ["python", script_path],
                capture_output=True,
                text=True,
                timeout=300  # 5 minutos máximo
            )
            
            if result.returncode == 0:
                output = result.stdout[:200]  # Primeros 200 caracteres
                return f"Script ejecutado correctamente. {output}"
            else:
                error = result.stderr[:200]
                return f"Error al ejecutar script: {error}"
                
        except subprocess.TimeoutExpired:
            return "El script está tardando mucho. Verifica manualmente."
        except Exception as e:
            return f"Error: {str(e)}"
    
    def open_jupyter(self, notebook_name=None):
        """
        Abre Jupyter Notebook/Lab
        
        Args:
            notebook_name: Nombre del notebook (opcional)
        
        Returns:
            str: Mensaje de confirmación
        """
        try:
            if notebook_name:
                # Abrir notebook específico
                if not notebook_name.endswith('.ipynb'):
                    notebook_name += '.ipynb'
                
                notebook_path = os.path.join(self.project_dir, notebook_name)
                if os.path.exists(notebook_path):
                    subprocess.Popen(["jupyter", "notebook", notebook_path])
                    return f"Abriendo notebook: {notebook_name}"
                else:
                    # Intentar con jupyter lab
                    subprocess.Popen(["jupyter", "lab", notebook_path])
                    return f"Abriendo notebook en Jupyter Lab: {notebook_name}"
            else:
                # Abrir Jupyter Lab/Notebook
                try:
                    subprocess.Popen(["jupyter", "lab"])
                    return "Abriendo Jupyter Lab..."
                except:
                    subprocess.Popen(["jupyter", "notebook"])
                    return "Abriendo Jupyter Notebook..."
                    
        except Exception as e:
            return f"Error al abrir Jupyter: {str(e)}. ¿Está instalado?"
    
    def activate_venv(self, venv_name="venv"):
        """
        Activa un entorno virtual
        
        Args:
            venv_name: Nombre del entorno virtual
        
        Returns:
            str: Mensaje de confirmación
        """
        try:
            if self.system == "windows":
                venv_path = os.path.join(self.project_dir, venv_name, "Scripts", "activate.bat")
                if os.path.exists(venv_path):
                    # En Windows, necesitamos usar cmd
                    subprocess.Popen(["cmd", "/c", venv_path], shell=True)
                    return f"Activando entorno virtual: {venv_name}"
                else:
                    return f"No se encontró el entorno virtual: {venv_name}"
            else:
                venv_path = os.path.join(self.project_dir, venv_name, "bin", "activate")
                if os.path.exists(venv_path):
                    return f"Para activar en Linux/Mac, ejecuta: source {venv_path}"
                else:
                    return f"No se encontró el entorno virtual: {venv_name}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def search_datasets(self, query):
        """
        Busca datasets en internet
        
        Args:
            query: Término de búsqueda
        
        Returns:
            str: Mensaje con enlaces
        """
        try:
            import urllib.parse
            search_urls = {
                "kaggle": f"https://www.kaggle.com/datasets?search={urllib.parse.quote(query)}",
                "uci": f"https://archive.ics.uci.edu/ml/index.php?search={urllib.parse.quote(query)}",
                "google": f"https://www.google.com/search?q=dataset+{urllib.parse.quote(query)}"
            }
            
            # Abrir en navegador
            if self.system == "windows":
                subprocess.Popen(["start", search_urls["kaggle"]], shell=True)
            elif self.system == "linux":
                subprocess.Popen(["xdg-open", search_urls["kaggle"]])
            elif self.system == "darwin":
                subprocess.Popen(["open", search_urls["kaggle"]])
            
            return f"Buscando datasets sobre '{query}' en Kaggle. También puedes buscar en UCI ML Repository."
            
        except Exception as e:
            return f"Error al buscar datasets: {str(e)}"
    
    def quick_calculation(self, expression):
        """
        Realiza cálculos rápidos
        
        Args:
            expression: Expresión matemática (ej: "850/1000", "0.85*100")
        
        Returns:
            str: Resultado del cálculo
        """
        try:
            # Limpiar expresión
            expression = expression.replace(" ", "").replace(",", ".")
            
            # Evaluar de forma segura
            allowed_chars = set("0123456789+-*/.()%")
            if all(c in allowed_chars for c in expression):
                result = eval(expression)
                return f"Resultado: {result}"
            else:
                return "Expresión no válida. Solo números y operadores básicos."
        except Exception as e:
            return f"Error en el cálculo: {str(e)}"
    
    def open_documentation(self, library_name):
        """
        Abre documentación de una librería
        
        Args:
            library_name: Nombre de la librería (pandas, sklearn, numpy, etc.)
        
        Returns:
            str: Mensaje de confirmación
        """
        try:
            docs_urls = {
                "pandas": "https://pandas.pydata.org/docs/",
                "numpy": "https://numpy.org/doc/",
                "sklearn": "https://scikit-learn.org/stable/",
                "matplotlib": "https://matplotlib.org/stable/",
                "seaborn": "https://seaborn.pydata.org/",
                "tensorflow": "https://www.tensorflow.org/api_docs",
                "pytorch": "https://pytorch.org/docs/stable/",
                "scipy": "https://docs.scipy.org/doc/scipy/",
            }
            
            library_lower = library_name.lower()
            if library_lower in docs_urls:
                url = docs_urls[library_lower]
            else:
                # Búsqueda genérica
                url = f"https://www.google.com/search?q={library_name}+python+documentation"
            
            if self.system == "windows":
                subprocess.Popen(["start", url], shell=True)
            elif self.system == "linux":
                subprocess.Popen(["xdg-open", url])
            elif self.system == "darwin":
                subprocess.Popen(["open", url])
            
            return f"Abriendo documentación de {library_name}..."
            
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_system_resources(self):
        """
        Obtiene información de recursos del sistema
        
        Returns:
            str: Información de CPU y RAM
        """
        try:
            if self.system == "windows":
                # CPU
                cpu_result = subprocess.run(
                    ["wmic", "cpu", "get", "loadpercentage"],
                    capture_output=True,
                    text=True
                )
                
                # RAM
                ram_result = subprocess.run(
                    ["wmic", "OS", "get", "TotalVisibleMemorySize,FreePhysicalMemory"],
                    capture_output=True,
                    text=True
                )
                
                return "Información de recursos obtenida. Revisa la consola para detalles."
            else:
                # Linux/Mac
                import psutil
                cpu = psutil.cpu_percent(interval=1)
                ram = psutil.virtual_memory()
                return f"CPU: {cpu}% | RAM: {ram.percent}% usado ({ram.used/1024**3:.1f}GB / {ram.total/1024**3:.1f}GB)"
        except Exception as e:
            return f"Error al obtener recursos: {str(e)}"
    
    def analyze_data_file(self, file_name=None):
        """
        Analiza un archivo de datos (CSV, Excel, etc.)
        
        Args:
            file_name: Nombre del archivo (opcional, usa el primero encontrado)
        
        Returns:
            str: Resumen del análisis
        """
        if not self.data_analyzer:
            return "Analizador de datos no disponible. Instala pandas: pip install pandas"
        
        return self.data_analyzer.analyze_csv(file_name)
    
    def list_data_files(self):
        """
        Lista archivos de datos disponibles
        
        Returns:
            str: Lista de archivos
        """
        if not self.data_analyzer:
            return "Analizador de datos no disponible. Instala pandas: pip install pandas"
        
        return self.data_analyzer.list_data_files()
    
    def get_column_info(self, file_name, column_name):
        """
        Obtiene información de una columna específica
        
        Args:
            file_name: Nombre del archivo
            column_name: Nombre de la columna
        
        Returns:
            str: Información de la columna
        """
        if not self.data_analyzer:
            return "Analizador de datos no disponible. Instala pandas: pip install pandas"
        
        return self.data_analyzer.get_column_info(file_name, column_name)
    
    def analyze_latest_csv(self, folder_path=None):
        """
        Analiza el CSV más reciente en una carpeta (por defecto Descargas)
        
        Args:
            folder_path: Ruta de la carpeta (opcional)
        
        Returns:
            str: Resumen del análisis
        """
        if not self.data_analyzer:
            return "Analizador de datos no disponible. Instala pandas: pip install pandas"
        
        return self.data_analyzer.analyze_latest_csv(folder_path)
    
    def search_and_analyze_csv(self, search_term):
        """
        Busca y analiza un CSV que coincida con un término
        
        Args:
            search_term: Término de búsqueda
        
        Returns:
            str: Resumen del análisis
        """
        if not self.data_analyzer:
            return "Analizador de datos no disponible. Instala pandas: pip install pandas"
        
        return self.data_analyzer.search_and_analyze_csv(search_term)

