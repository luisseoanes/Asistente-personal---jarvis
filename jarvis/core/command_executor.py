"""
Módulo para ejecutar comandos del sistema (abrir apps, control de música, etc.)
"""
import subprocess
import platform
import pyautogui
import time
import json
import os
import shutil
import re

# Importar winreg solo en Windows
try:
    import winreg
except ImportError:
    winreg = None

from jarvis.core.system_control import SystemControl
from jarvis.core.data_science_helper import DataScienceHelper

# Importar ReminderSystem
try:
    from jarvis.core.reminder_system import ReminderSystem
    REMINDER_SYSTEM_AVAILABLE = True
except ImportError:
    REMINDER_SYSTEM_AVAILABLE = False

class CommandExecutor:
    def __init__(self, config_file=None):
        self.system = platform.system().lower()
        
        # Si no se proporciona config_file, buscar en config/
        if config_file is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            config_file = os.path.join(base_dir, "config", "config.json")
        
        self.config = self.load_config(config_file)
        self.commands = self.config.get("commands", {})
        self.system_control = SystemControl()
        
        # Importar SpotifyControl solo si está disponible
        try:
            from jarvis.core.spotify_control import SpotifyControl
            self.spotify_control = SpotifyControl()
        except Exception as e:
            print(f"[WARN] SpotifyControl no disponible: {e}")
            self.spotify_control = None
        
        # Helper para ciencia de datos
        try:
            self.ds_helper = DataScienceHelper()
        except Exception as e:
            print(f"[WARN] DataScienceHelper no disponible: {e}")
            self.ds_helper = None
        
        # Sistema de recordatorios
        if REMINDER_SYSTEM_AVAILABLE:
            try:
                self.reminder_system = ReminderSystem()
            except Exception as e:
                print(f"[WARN] ReminderSystem no disponible: {e}")
                self.reminder_system = None
        else:
            self.reminder_system = None
        
        # Cache de rutas encontradas (para no buscar cada vez)
        self._path_cache = {}
    
    def load_config(self, config_file):
        """Carga la configuración desde JSON"""
        try:
            if os.path.exists(config_file):
                with open(config_file, "r", encoding="utf-8") as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error al cargar configuración: {e}")
        return {}
    
    def execute_command(self, command_text):
        """Ejecuta un comando basado en el texto de voz"""
        command_lower = command_text.lower()
        
        # PRIORIDAD 1: Comandos de música/Spotify (ALTA PRIORIDAD)
        # Debe ir ANTES de "abrir aplicaciones" para evitar conflictos
        if any(word in command_lower for word in ["pon", "poner", "reproduce", "reproducir", "ponme"]):
            # Verificar que no sea solo "abre spotify" (ese es abrir app, no música)
            if not (command_lower.strip() in ["spotify", "pon spotify", "abre spotify", "abrir spotify"] or 
                    (command_lower.startswith("abre") and "spotify" in command_lower)):
                return self.handle_music_command(command_text)
        
        # PRIORIDAD 2: Comandos de recordatorios
        if self.reminder_system:
            if any(word in command_lower for word in ["recuérdame", "recuerdame", "recuerda", "recordatorio", "recordatorios", "alarma", "avísame", "avisame"]):
                return self.handle_reminder_command(command_text)
        
        # PRIORIDAD 3: Comandos de búsqueda web
        if any(word in command_lower for word in ["busca", "búscame", "buscar", "búsca", "encuentra", "muéstrame", "buscar en"]):
            return self.handle_search_command(command_text)
        
        # PRIORIDAD 4: Comandos de volumen
        if any(word in command_lower for word in ["volumen", "vol", "sonido"]):
            return self.handle_volume_command(command_text)
        
        # PRIORIDAD 5: Comandos para abrir aplicaciones
        # IMPORTANTE: Solo si NO contiene palabras de música
        if any(word in command_lower for word in ["abre", "abrir", "abre el", "abre la", "abre los", "abre las", "inicia", "ejecuta", "lanza"]):
            # Verificar que no sea un comando de música mal interpretado
            music_keywords = ["pon", "poner", "reproduce", "reproducir", "ponme"]
            if not any(word in command_lower for word in music_keywords):
                return self.open_application(command_text)
        
        # PRIORIDAD 6: Comandos para ciencia de datos
        if self.ds_helper:
            # Ejecutar scripts Python
            if any(word in command_lower for word in ["ejecuta", "ejecutar", "corre", "correr", "run"]) and any(word in command_lower for word in ["script", "archivo", "python", ".py"]):
                return self.handle_ds_command(command_text)
            
            # Jupyter
            if any(word in command_lower for word in ["jupyter", "notebook", "cuaderno"]):
                return self.handle_ds_command(command_text)
            
            # Entornos virtuales
            if any(word in command_lower for word in ["entorno", "venv", "conda", "ambiente virtual"]):
                return self.handle_ds_command(command_text)
            
            # Búsqueda de datasets
            if any(word in command_lower for word in ["dataset", "datos", "data"]) and any(word in command_lower for word in ["busca", "encuentra", "buscar"]):
                return self.handle_ds_command(command_text)
            
            # Documentación
            if any(word in command_lower for word in ["documentación", "documentacion", "docs", "ayuda"]) and any(word in command_lower for word in ["pandas", "numpy", "sklearn", "matplotlib", "seaborn"]):
                return self.handle_ds_command(command_text)
            
            # Cálculos rápidos
            if any(word in command_lower for word in ["calcula", "calcular", "cuánto es", "cuanto es"]):
                return self.handle_ds_command(command_text)
        
        # PRIORIDAD 7: Comandos para cerrar aplicaciones
        if any(word in command_lower for word in ["cierra", "cerrar", "detén", "detener", "termina"]):
            return self.close_application(command_text)
        
        return None
    
    def open_application(self, command_text):
        """Abre una aplicación basada en el comando"""
        command_lower = command_text.lower()
        
        # Buscar en la configuración primero
        for app_name, app_config in self.commands.items():
            keywords = app_config.get("keywords", [])
            if any(keyword in command_lower for keyword in keywords):
                return self._launch_app(app_name, app_config)
        
        # Detección directa de nombres comunes
        if "spotify" in command_lower:
            return self._launch_spotify()
        elif "obsidian" in command_lower:
            return self._launch_obsidian()
        elif "edge" in command_lower or "microsoft edge" in command_lower:
            return self._launch_edge()
        elif "code" in command_lower or "vscode" in command_lower or "visual studio code" in command_lower:
            return self._launch_vscode()
        elif "chrome" in command_lower or "navegador" in command_lower:
            return self._launch_chrome()
        elif "notepad" in command_lower or "bloc" in command_lower:
            return self._launch_notepad()
        
        # Si no está en la configuración, intentar abrir cualquier aplicación
        # Extraer el nombre de la aplicación del comando
        app_name = self._extract_app_name(command_text)
        if app_name:
            return self._launch_any_app(app_name)
        
        return "No pude identificar qué aplicación quieres abrir."
    
    def _launch_app(self, app_name, app_config):
        """Lanza una aplicación usando la configuración"""
        try:
            paths = app_config.get("paths", {})
            path = paths.get(self.system)
            
            if not path:
                return f"No hay configuración para {app_name} en {self.system}"
            
            if self.system == "windows":
                # En Windows, intentar ejecutar directamente
                subprocess.Popen(path, shell=True)
            elif self.system == "linux":
                subprocess.Popen(path.split())
            elif self.system == "darwin":  # macOS
                subprocess.Popen(path.split())
            
            return f"Abriendo {app_name}..."
        except Exception as e:
            return f"Error al abrir {app_name}: {str(e)}"
    
    def _launch_spotify(self):
        """Lanza Spotify específicamente - Optimizado para velocidad"""
        try:
            if self.system == "windows":
                # 1. Primero verificar si hay ruta configurada en config.json
                spotify_config = self.commands.get("spotify", {})
                configured_path = spotify_config.get("paths", {}).get("windows", "")
                
                # Si hay ruta configurada y es absoluta, usarla directamente
                if configured_path and os.path.isabs(configured_path) and os.path.exists(configured_path):
                    subprocess.Popen(configured_path, shell=True)
                    return "Abriendo Spotify..."
                
                # 2. Verificar cache
                if "spotify" in self._path_cache:
                    cached_path = self._path_cache["spotify"]
                    if os.path.exists(cached_path):
                        subprocess.Popen(cached_path, shell=True)
                        return "Abriendo Spotify..."
                
                # 3. Intentar desde PATH (más rápido)
                spotify_exe = shutil.which("spotify.exe") or shutil.which("spotify")
                if spotify_exe:
                    self._path_cache["spotify"] = spotify_exe
                    subprocess.Popen(spotify_exe, shell=True)
                    return "Abriendo Spotify..."
                
                # 4. Buscar en registro de Windows (rápido)
                if winreg:
                    try:
                        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\Spotify.exe") as key:
                            reg_path = winreg.QueryValue(key, None)
                            if reg_path and os.path.exists(reg_path):
                                self._path_cache["spotify"] = reg_path
                                subprocess.Popen(reg_path, shell=True)
                                return "Abriendo Spotify..."
                    except:
                        pass
                
                # 5. Ruta más común (último recurso)
                common_path = os.path.expanduser("~/AppData/Roaming/Spotify/Spotify.exe")
                if os.path.exists(common_path):
                    self._path_cache["spotify"] = common_path
                    subprocess.Popen(common_path, shell=True)
                    return "Abriendo Spotify..."
                
                return "No pude encontrar Spotify. Ejecuta: python scripts/find_spotify_path.py"
                
            elif self.system == "linux":
                subprocess.Popen(["spotify"])
            elif self.system == "darwin":
                subprocess.Popen(["open", "-a", "Spotify"])
            
            return "Abriendo Spotify..."
        except Exception as e:
            return f"Error al abrir Spotify: {str(e)}"
    
    def _launch_chrome(self):
        """Lanza Chrome"""
        try:
            if self.system == "windows":
                subprocess.Popen("chrome.exe", shell=True)
            elif self.system == "linux":
                subprocess.Popen(["google-chrome"])
            elif self.system == "darwin":
                subprocess.Popen(["open", "-a", "Google Chrome"])
            return "Abriendo Chrome..."
        except Exception as e:
            return f"Error al abrir Chrome: {str(e)}"
    
    def _launch_obsidian(self):
        """Lanza Obsidian"""
        try:
            obsidian_config = self.commands.get("obsidian", {})
            obsidian_path = obsidian_config.get("paths", {}).get(self.system)
            
            if obsidian_path and os.path.exists(obsidian_path):
                subprocess.Popen(obsidian_path, shell=True)
                return "Abriendo Obsidian..."
            else:
                # Fallback
                if self.system == "windows":
                    subprocess.Popen("obsidian.exe", shell=True)
                elif self.system == "linux":
                    subprocess.Popen(["obsidian"])
                elif self.system == "darwin":
                    subprocess.Popen(["open", "-a", "Obsidian"])
                return "Abriendo Obsidian..."
        except Exception as e:
            return f"Error al abrir Obsidian: {str(e)}"
    
    def _launch_edge(self):
        """Lanza Microsoft Edge"""
        try:
            edge_config = self.commands.get("edge", {})
            edge_path = edge_config.get("paths", {}).get(self.system, "msedge.exe")
            
            if self.system == "windows":
                if os.path.exists(edge_path):
                    subprocess.Popen(edge_path, shell=True)
                else:
                    subprocess.Popen("msedge.exe", shell=True)
            elif self.system == "linux":
                subprocess.Popen(["microsoft-edge"])
            elif self.system == "darwin":
                subprocess.Popen(["open", "-a", "Microsoft Edge"])
            return "Abriendo Microsoft Edge..."
        except Exception as e:
            return f"Error al abrir Edge: {str(e)}"
    
    def _launch_vscode(self):
        """Lanza Visual Studio Code"""
        try:
            vscode_config = self.commands.get("vscode", {})
            vscode_path = vscode_config.get("paths", {}).get(self.system)
            
            if vscode_path and os.path.exists(vscode_path):
                subprocess.Popen(vscode_path, shell=True)
                return "Abriendo Visual Studio Code..."
            else:
                # Fallback
                if self.system == "windows":
                    subprocess.Popen("code.exe", shell=True)
                elif self.system == "linux":
                    subprocess.Popen(["code"])
                elif self.system == "darwin":
                    subprocess.Popen(["open", "-a", "Visual Studio Code"])
                return "Abriendo Visual Studio Code..."
        except Exception as e:
            return f"Error al abrir Visual Studio Code: {str(e)}"
    
    def _launch_notepad(self):
        """Lanza Notepad/Bloc de notas"""
        try:
            if self.system == "windows":
                subprocess.Popen("notepad.exe", shell=True)
            elif self.system == "linux":
                subprocess.Popen(["gedit"])
            elif self.system == "darwin":
                subprocess.Popen(["open", "-a", "TextEdit"])
            return "Abriendo editor de texto..."
        except Exception as e:
            return f"Error al abrir editor: {str(e)}"
    
    def handle_music_command(self, command_text):
        """Maneja comandos de música (poner artista, canción, playlist, etc.)"""
        if not self.spotify_control:
            # Fallback al método legacy si SpotifyControl no está disponible
            return self._handle_music_command_legacy(command_text)
        
        command_lower = command_text.lower()
        
        # Comandos de control de reproducción
        if any(word in command_lower for word in ["pausa", "pause", "detén", "detener"]):
            return self.spotify_control.control_playback("pause")
        
        if any(word in command_lower for word in ["reproduce", "play", "continuar", "sigue"]) and len(command_text.split()) == 1:
            # Solo "reproduce" sin más texto, reanudar
            return self.spotify_control.control_playback("play")
        
        if any(word in command_lower for word in ["siguiente", "next", "siguiente canción"]):
            return self.spotify_control.control_playback("next")
        
        if any(word in command_lower for word in ["anterior", "previous", "canción anterior", "atrás"]):
            return self.spotify_control.control_playback("previous")
        
        if any(word in command_lower for word in ["aleatorio", "shuffle", "mezclar"]):
            return self.spotify_control.control_playback("shuffle")
        
        if any(word in command_lower for word in ["repetir", "repeat", "loop"]):
            return self.spotify_control.control_playback("repeat")
        
        # Si dice "pon spotify" o "abre spotify", solo abrir Spotify
        if command_lower.strip() in ["spotify", "pon spotify", "abre spotify", "abrir spotify"]:
            result = self._launch_spotify()
            time.sleep(2)
            return result
        
        # Detectar tipo de búsqueda
        search_type = "auto"  # auto-detect
        
        # Detectar si es playlist
        if any(word in command_lower for word in ["playlist", "lista", "lista de reproducción"]):
            search_type = "playlist"
            # Remover palabras clave para obtener el nombre
            for word in ["playlist", "lista", "lista de reproducción", "reproduce", "pon", "poner"]:
                command_lower = command_lower.replace(word, "").strip()
        
        # Detectar si es álbum
        elif any(word in command_lower for word in ["álbum", "album", "disco"]):
            search_type = "album"
            for word in ["álbum", "album", "disco", "reproduce", "pon", "poner"]:
                command_lower = command_lower.replace(word, "").strip()
        
        # Detectar si es canción específica
        elif any(word in command_lower for word in ["canción", "cancion", "song", "tema"]):
            search_type = "song"
            for word in ["canción", "cancion", "song", "tema", "reproduce", "pon", "poner"]:
                command_lower = command_lower.replace(word, "").strip()
        
        # Extraer nombre del artista/canción/playlist
        # Remover palabras de comando
        parts = command_text.split()
        start_idx = 0
        
        # Buscar después de palabras de comando
        command_words = ["pon", "poner", "reproduce", "reproducir", "busca", "buscar", "ponme", "ponme"]
        for i, part in enumerate(parts):
            if part.lower() in command_words:
                start_idx = i + 1
                break
        
        # También remover "en spotify" si está
        search_query_parts = parts[start_idx:]
        if "spotify" in [p.lower() for p in search_query_parts]:
            search_query_parts = [p for p in search_query_parts if p.lower() != "spotify"]
        
        search_query = " ".join(search_query_parts).strip()
        
        if not search_query or len(search_query) == 0:
            return "No especificaste qué reproducir. Por ejemplo: 'reproduce Bad Bunny' o 'pon mi playlist favorita'"
        
        # Usar el controlador avanzado de Spotify
        try:
            if search_type == "playlist":
                return self.spotify_control.play_playlist(search_query)
            elif search_type == "album":
                return self.spotify_control.play_album(search_query)
            elif search_type == "song":
                return self.spotify_control.play_song(search_query)
            else:
                # Auto-detect: intentar como artista primero
                return self.spotify_control.play_artist(search_query)
        except Exception as e:
            return f"Error al reproducir en Spotify: {str(e)}"
    
    def handle_ds_command(self, command_text):
        """Maneja comandos relacionados con ciencia de datos"""
        if not self.ds_helper:
            return "Funcionalidades de ciencia de datos no disponibles"
        
        command_lower = command_text.lower()
        
        # Ejecutar script Python
        if any(word in command_lower for word in ["ejecuta", "ejecutar", "corre", "correr", "run"]):
            # Extraer nombre del script
            words = command_text.split()
            script_name = None
            for i, word in enumerate(words):
                if word.lower() in ["script", "archivo", "python"] and i + 1 < len(words):
                    script_name = words[i + 1]
                    break
                elif word.endswith('.py'):
                    script_name = word
                    break
            
            if script_name:
                return self.ds_helper.execute_python_script(script_name)
            else:
                return "No especificaste qué script ejecutar. Ejemplo: 'ejecuta mi_script.py'"
        
        # Jupyter
        if "jupyter" in command_lower or "notebook" in command_lower or "cuaderno" in command_lower:
            # Extraer nombre del notebook si existe
            words = command_text.split()
            notebook_name = None
            for i, word in enumerate(words):
                if word.lower() in ["notebook", "cuaderno"] and i + 1 < len(words):
                    notebook_name = words[i + 1]
                    break
                elif word.endswith('.ipynb'):
                    notebook_name = word
                    break
            
            return self.ds_helper.open_jupyter(notebook_name)
        
        # Entornos virtuales
        if any(word in command_lower for word in ["entorno", "venv", "conda", "ambiente"]):
            # Extraer nombre del entorno
            words = command_text.split()
            venv_name = "venv"  # Por defecto
            for i, word in enumerate(words):
                if word.lower() in ["entorno", "venv", "conda", "ambiente"] and i + 1 < len(words):
                    venv_name = words[i + 1]
                    break
            return self.ds_helper.activate_venv(venv_name)
        
        # Búsqueda de datasets
        if "dataset" in command_lower or ("datos" in command_lower and "busca" in command_lower):
            # Extraer término de búsqueda
            search_terms = ["dataset", "datos", "data"]
            query = command_text
            for term in search_terms:
                if term in command_lower:
                    idx = command_lower.find(term)
                    query = command_text[idx + len(term):].strip()
                    # Remover palabras de comando
                    for word in ["busca", "buscar", "encuentra", "sobre", "de"]:
                        query = query.replace(word, "").strip()
                    break
            if query:
                return self.ds_helper.search_datasets(query)
            else:
                return "No especificaste qué buscar. Ejemplo: 'busca datasets de machine learning'"
        
        # Documentación
        if "documentación" in command_lower or "documentacion" in command_lower or "docs" in command_lower:
            # Extraer nombre de librería
            libraries = ["pandas", "numpy", "sklearn", "matplotlib", "seaborn", "tensorflow", "pytorch", "scipy"]
            for lib in libraries:
                if lib in command_lower:
                    return self.ds_helper.open_documentation(lib)
            return "Especifica una librería. Ejemplo: 'documentación de pandas'"
        
        # Cálculos rápidos
        if "calcula" in command_lower or "calcular" in command_lower or "cuánto es" in command_lower or "cuanto es" in command_lower:
            # Extraer expresión matemática
            words = command_text.split()
            expression = None
            for i, word in enumerate(words):
                if word.lower() in ["calcula", "calcular", "es"] and i + 1 < len(words):
                    expression = " ".join(words[i + 1:])
                    break
            if expression:
                return self.ds_helper.quick_calculation(expression)
            else:
                return "No especificaste qué calcular. Ejemplo: 'calcula 850 dividido 1000'"
        
        # Análisis de datos
        if any(word in command_lower for word in ["analiza", "analizar", "analisis", "análisis", "revisa", "revisar"]):
            # Caso especial: último CSV descargado
            if any(word in command_lower for word in ["último", "ultimo", "reciente", "descargado", "descargas"]):
                if any(word in command_lower for word in ["csv", "archivo", "datos", "data"]):
                    # Extraer carpeta si se especifica
                    folder_path = None
                    if "descargas" in command_lower or "descargado" in command_lower:
                        # Ya está configurado para usar Descargas por defecto
                        pass
                    elif "carpeta" in command_lower or "directorio" in command_lower:
                        # Intentar extraer ruta de carpeta
                        words = command_text.split()
                        for i, word in enumerate(words):
                            if word.lower() in ["carpeta", "directorio"] and i + 1 < len(words):
                                folder_path = words[i + 1]
                                break
                    
                    return self.ds_helper.analyze_latest_csv(folder_path)
            
            # Buscar CSV por término
            if any(word in command_lower for word in ["busca", "buscar", "encuentra", "encuentre"]):
                # Extraer término de búsqueda
                words = command_text.split()
                search_term = None
                for i, word in enumerate(words):
                    if word.lower() in ["busca", "buscar", "encuentra", "encuentre"] and i + 1 < len(words):
                        # Tomar las siguientes palabras como término de búsqueda
                        search_terms = []
                        for j in range(i + 1, len(words)):
                            if words[j].lower() in ["y", "el", "la", "los", "las", "de", "en", "csv"]:
                                continue
                            search_terms.append(words[j])
                        if search_terms:
                            search_term = " ".join(search_terms)
                        break
                
                if search_term:
                    return self.ds_helper.search_and_analyze_csv(search_term)
            
            # Análisis de archivo específico
            if any(word in command_lower for word in ["csv", "datos", "archivo", "data"]):
                # Extraer nombre del archivo si existe
                words = command_text.split()
                file_name = None
                for i, word in enumerate(words):
                    if word.lower() in ["csv", "archivo", "datos"] and i + 1 < len(words):
                        file_name = words[i + 1]
                        break
                    elif word.endswith('.csv'):
                        file_name = word
                        break
                return self.ds_helper.analyze_data_file(file_name)
            else:
                return "Especifica qué archivo analizar. Ejemplo: 'analiza mi_datos.csv' o 'analiza el último CSV descargado'"
        
        # Listar archivos de datos
        if any(word in command_lower for word in ["lista", "listar", "muestra"]) and any(word in command_lower for word in ["archivos", "datos", "csv"]):
            return self.ds_helper.list_data_files()
        
        # Información de columna
        if any(word in command_lower for word in ["columna", "información", "info"]) and any(word in command_lower for word in ["columna", "variable"]):
            # Extraer nombre de archivo y columna
            words = command_text.split()
            file_name = None
            column_name = None
            for i, word in enumerate(words):
                if word.endswith('.csv') and file_name is None:
                    file_name = word
                elif word.lower() == "columna" and i + 1 < len(words):
                    column_name = words[i + 1]
            
            if file_name and column_name:
                return self.ds_helper.get_column_info(file_name, column_name)
            else:
                return "Especifica archivo y columna. Ejemplo: 'información de la columna edad en datos.csv'"
        
        return "Comando de ciencia de datos no reconocido"
    
    def _handle_music_command_legacy(self, command_text):
        """Método legacy para control de música (fallback)"""
        command_lower = command_text.lower()
        
        if "spotify" in command_lower:
            result = self._launch_spotify()
            time.sleep(2)
            return result
        
        if "spotify" not in command_lower:
            self._launch_spotify()
            time.sleep(3)
        
        parts = command_text.split()
        try:
            start_idx = 0
            for i, part in enumerate(parts):
                if part.lower() in ["pon", "poner", "reproduce"]:
                    start_idx = i + 1
                    break
            
            search_query = " ".join(parts[start_idx:])
            
            if search_query:
                pyautogui.hotkey('ctrl', 'l')
                time.sleep(0.5)
                pyautogui.write(search_query, interval=0.1)
                time.sleep(0.5)
                pyautogui.press('enter')
                time.sleep(1)
                pyautogui.press('enter')
                return f"Buscando y reproduciendo {search_query} en Spotify..."
            else:
                return "No pude identificar qué quieres reproducir."
        except Exception as e:
            return f"Error al reproducir música: {str(e)}"
    
    def _extract_app_name(self, command_text):
        """Extrae el nombre de la aplicación del comando de voz"""
        # Remover palabras comunes
        words_to_remove = ["abre", "abrir", "abre el", "abre la", "ejecuta", "inicia", "lanza"]
        text = command_text.lower()
        
        for word in words_to_remove:
            text = text.replace(word, "").strip()
        
        # Remover artículos
        articles = ["el", "la", "los", "las", "un", "una"]
        words = text.split()
        words = [w for w in words if w not in articles]
        
        return " ".join(words).strip() if words else None
    
    def _launch_any_app(self, app_name):
        """Intenta abrir cualquier aplicación en Windows sin configuración previa"""
        if self.system != "windows":
            return f"La apertura automática de aplicaciones solo está disponible en Windows."
        
        app_name_lower = app_name.lower()
        
        # Mapeo de nombres comunes en español a ejecutables
        name_mapping = {
            "calculadora": "calc.exe",
            "paint": "mspaint.exe",
            "word": "winword.exe",
            "excel": "excel.exe",
            "powerpoint": "powerpnt.exe",
            "visual studio code": "code.exe",
            "vscode": "code.exe",
            "code": "code.exe",
            "discord": "discord.exe",
            "steam": "steam.exe",
            "whatsapp": "whatsapp.exe",
            "telegram": "telegram.exe",
            "firefox": "firefox.exe",
            "edge": "msedge.exe",
            "microsoft edge": "msedge.exe",
            "visual studio": "devenv.exe",
            "photoshop": "photoshop.exe",
            "premiere": "premiere pro.exe",
        }
        
        # Verificar mapeo primero
        if app_name_lower in name_mapping:
            exe_name = name_mapping[app_name_lower]
            result = self._try_launch_exe(exe_name)
            if result:
                return result
        
        # Intentar con el nombre directamente (agregando .exe si no lo tiene)
        exe_name = app_name if app_name.endswith('.exe') else f"{app_name}.exe"
        result = self._try_launch_exe(exe_name)
        if result:
            return result
        
        # Intentar sin .exe
        result = self._try_launch_exe(app_name)
        if result:
            return result
        
        # Buscar en el registro de Windows (aplicaciones instaladas)
        if winreg:
            app_path = self._find_app_in_registry(app_name)
            if app_path:
                try:
                    subprocess.Popen(app_path, shell=True)
                    return f"Abriendo {app_name}..."
                except Exception as e:
                    pass
        
        # Último intento: buscar en Program Files
        try:
            program_paths = [
                os.path.join(os.environ.get('ProgramFiles', ''), app_name, f"{app_name}.exe"),
                os.path.join(os.environ.get('ProgramFiles(x86)', ''), app_name, f"{app_name}.exe"),
                os.path.join(os.environ.get('LOCALAPPDATA', ''), app_name, f"{app_name}.exe"),
            ]
            
            for path in program_paths:
                if os.path.exists(path):
                    subprocess.Popen(path, shell=True)
                    return f"Abriendo {app_name}..."
        except:
            pass
        
        return f"No pude encontrar o abrir '{app_name}'. Asegúrate de que esté instalada o agrega la ruta en config.json."
    
    def _try_launch_exe(self, exe_name):
        """Intenta lanzar un ejecutable usando varios métodos"""
        # Método 1: Buscar en PATH
        exe_path = shutil.which(exe_name)
        if exe_path:
            try:
                subprocess.Popen(exe_path, shell=True)
                return f"Abriendo {exe_name}..."
            except:
                pass
        
        # Método 2: Intentar ejecutar directamente (funciona si está en PATH)
        try:
            subprocess.Popen(exe_name, shell=True)
            # Dar un momento para ver si funciona
            time.sleep(0.5)
            return f"Abriendo {exe_name}..."
        except:
            pass
        
        return None
    
    def _find_app_in_registry(self, app_name):
        """Busca una aplicación en el registro de Windows"""
        if self.system != "windows" or not winreg:
            return None
        
        try:
            # Buscar en las claves comunes del registro
            registry_paths = [
                (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths"),
                (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths"),
            ]
            
            app_name_lower = app_name.lower()
            
            for hkey, base_path in registry_paths:
                try:
                    with winreg.OpenKey(hkey, base_path) as key:
                        for i in range(winreg.QueryInfoKey(key)[0]):
                            subkey_name = winreg.EnumKey(key, i)
                            if app_name_lower in subkey_name.lower():
                                try:
                                    with winreg.OpenKey(key, subkey_name) as subkey:
                                        path = winreg.QueryValue(subkey, None)
                                        if path and os.path.exists(path):
                                            return path
                                except:
                                    continue
                except:
                    continue
        except Exception as e:
            pass
        
        return None
    
    def handle_volume_command(self, command_text):
        """Maneja comandos de volumen"""
        command_lower = command_text.lower()
        
        # Silenciar
        if "silencia" in command_lower or "silenciar" in command_lower or "mute" in command_lower:
            return self.system_control.mute()
        
        # Activar sonido
        if "activa" in command_lower or "activar" in command_lower or "unmute" in command_lower:
            return self.system_control.unmute()
        
        # Subir volumen
        if "sube" in command_lower or "aumenta" in command_lower or "subir" in command_lower:
            # Buscar número
            numbers = re.findall(r'\d+', command_text)
            amount = int(numbers[0]) if numbers else 10
            return self.system_control.volume_up(amount)
        
        # Bajar volumen
        if "baja" in command_lower or "reduce" in command_lower or "bajar" in command_lower:
            numbers = re.findall(r'\d+', command_text)
            amount = int(numbers[0]) if numbers else 10
            return self.system_control.volume_down(amount)
        
        # Establecer volumen específico
        numbers = re.findall(r'\d+', command_text)
        if numbers:
            level = int(numbers[0])
            return self.system_control.set_volume(level)
        
        # Obtener volumen actual
        current = self.system_control.get_volume()
        if current is not None:
            return f"El volumen está al {current}%"
        else:
            return "No pude obtener el volumen actual"
    
    def handle_search_command(self, command_text):
        """Maneja comandos de búsqueda web"""
        command_lower = command_text.lower()
        
        # Extraer término de búsqueda
        search_terms = ["busca", "búscame", "buscar", "búsca", "encuentra", "muéstrame", "buscar en"]
        query = command_text
        
        for term in search_terms:
            if term in command_lower:
                # Extraer lo que viene después del término de búsqueda
                idx = command_lower.find(term)
                query = command_text[idx + len(term):].strip()
                # Remover "en internet", "en google", etc.
                query = re.sub(r'\s+en\s+(internet|google|web|navegador)\s*$', '', query, flags=re.IGNORECASE)
                break
        
        if not query or len(query.strip()) == 0:
            return "No pude entender qué quieres buscar. Por ejemplo: 'búscame información sobre Python'"
        
        # Abrir navegador y buscar
        try:
            # Intentar abrir Edge primero (Windows)
            if self.system == "windows":
                edge_config = self.commands.get("edge", {})
                edge_path = edge_config.get("paths", {}).get("windows", "msedge.exe")
                
                # Construir URL de búsqueda
                import urllib.parse
                search_url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
                
                # Abrir Edge con la búsqueda
                subprocess.Popen([edge_path, search_url], shell=True)
                return f"Buscando '{query}' en internet..."
            else:
                # Linux/Mac
                import urllib.parse
                search_url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
                if self.system == "linux":
                    subprocess.Popen(["xdg-open", search_url])
                elif self.system == "darwin":
                    subprocess.Popen(["open", search_url])
                return f"Buscando '{query}' en internet..."
        except Exception as e:
            return f"Error al realizar búsqueda: {str(e)}"
    
    def close_application(self, command_text):
        """Cierra una aplicación"""
        # Usar Alt+F4 en Windows, Cmd+Q en Mac, etc.
        try:
            if self.system == "windows":
                pyautogui.hotkey('alt', 'f4')
            elif self.system == "linux":
                pyautogui.hotkey('alt', 'f4')
            elif self.system == "darwin":
                pyautogui.hotkey('command', 'q')
            return "Cerrando aplicación..."
        except Exception as e:
            return f"Error al cerrar aplicación: {str(e)}"

