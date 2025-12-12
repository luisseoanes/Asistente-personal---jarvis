"""
Control avanzado de Spotify usando la API de Windows y atajos de teclado
"""
import pyautogui
import time
import subprocess
import platform
import re
import os

# Importar para control de ventanas en Windows
try:
    if platform.system() == "Windows":
        import win32gui
        import win32con
        import win32process
        WIN32_AVAILABLE = True
    else:
        WIN32_AVAILABLE = False
except ImportError:
    WIN32_AVAILABLE = False

class SpotifyControl:
    """Control avanzado de Spotify"""
    
    def __init__(self):
        self.system = platform.system().lower()
        pyautogui.FAILSAFE = False  # Desactivar failsafe para evitar errores
        
    def ensure_spotify_open(self):
        """Asegura que Spotify esté abierto y activo"""
        try:
            # Verificar si Spotify está corriendo
            if self.system == "windows":
                result = subprocess.run(
                    ["tasklist", "/FI", "IMAGENAME eq Spotify.exe"],
                    capture_output=True,
                    text=True
                )
                if "Spotify.exe" not in result.stdout:
                    # Abrir Spotify
                    spotify_path = r"C:\Users\Luis Seoanes\AppData\Roaming\Spotify\Spotify.exe"
                    if os.path.exists(spotify_path):
                        subprocess.Popen(spotify_path, shell=True)
                        time.sleep(4)  # Esperar a que se abra completamente
                
                # Activar ventana de Spotify
                self._activate_spotify_window()
                return True
            return True
        except Exception as e:
            print(f"[WARN] Error verificando Spotify: {e}")
            return False
    
    def _activate_spotify_window(self):
        """Activa la ventana de Spotify usando Win32 API"""
        if not WIN32_AVAILABLE or self.system != "windows":
            # Fallback: usar Alt+Tab múltiples veces
            pyautogui.hotkey('alt', 'tab')
            time.sleep(0.5)
            return
        
        try:
            def enum_windows_callback(hwnd, windows):
                if win32gui.IsWindowVisible(hwnd):
                    window_title = win32gui.GetWindowText(hwnd)
                    if "spotify" in window_title.lower():
                        windows.append((hwnd, window_title))
                return True
            
            windows = []
            win32gui.EnumWindows(enum_windows_callback, windows)
            
            if windows:
                # Encontrar la ventana principal de Spotify
                for hwnd, title in windows:
                    # Activar la ventana
                    win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
                    win32gui.SetForegroundWindow(hwnd)
                    win32gui.BringWindowToTop(hwnd)
                    time.sleep(0.5)
                    return True
            
            # Si no se encuentra, usar método alternativo
            pyautogui.hotkey('alt', 'tab')
            time.sleep(0.5)
        except Exception as e:
            print(f"[WARN] Error activando ventana de Spotify: {e}")
            # Fallback
            pyautogui.hotkey('alt', 'tab')
            time.sleep(0.5)
    
    def search_and_play(self, query, search_type="artist"):
        """
        Busca y reproduce en Spotify
        
        Args:
            query: Término de búsqueda (artista, canción, playlist, etc.)
            search_type: "artist", "song", "playlist", "album", "auto"
        
        Returns:
            str: Mensaje de confirmación
        """
        try:
            print(f"[SPOTIFY] Buscando: {query} (tipo: {search_type})")
            
            # Asegurar que Spotify esté abierto Y activo
            if not self.ensure_spotify_open():
                return "No se pudo abrir Spotify"
            
            # Esperar un momento para asegurar que Spotify esté completamente activo
            time.sleep(1.5)
            
            # Verificar que Spotify esté activo (método adicional)
            self._activate_spotify_window()
            time.sleep(0.5)
            
            # Abrir búsqueda en Spotify (Ctrl+L)
            print("[SPOTIFY] Abriendo búsqueda...")
            pyautogui.hotkey('ctrl', 'l')
            time.sleep(0.8)  # Dar más tiempo para que se abra el campo de búsqueda
            
            # Limpiar campo de búsqueda y escribir query
            print(f"[SPOTIFY] Escribiendo: {query}")
            pyautogui.hotkey('ctrl', 'a')  # Seleccionar todo
            time.sleep(0.3)
            pyautogui.press('delete')  # Asegurar que esté limpio
            time.sleep(0.2)
            
            # Escribir la búsqueda letra por letra (más lento para evitar errores)
            pyautogui.write(query, interval=0.08)
            time.sleep(0.8)  # Esperar a que se escriba completamente
            
            # Presionar Enter para buscar
            print("[SPOTIFY] Buscando...")
            pyautogui.press('enter')
            time.sleep(2.0)  # Esperar resultados de búsqueda
            
            # Seleccionar primer resultado
            print("[SPOTIFY] Seleccionando resultado...")
            if search_type == "artist":
                # Para artistas, presionar flecha abajo para seleccionar el primer resultado
                pyautogui.press('down')
                time.sleep(0.4)
            
            # Reproducir (Enter)
            pyautogui.press('enter')
            time.sleep(0.5)
            
            print(f"[SPOTIFY] Comando completado")
            return f"Reproduciendo {query} en Spotify"
            
        except Exception as e:
            print(f"[ERROR] Error en Spotify: {e}")
            import traceback
            traceback.print_exc()
            return f"Error al buscar en Spotify: {str(e)}"
    
    def play_artist(self, artist_name):
        """Reproduce un artista específico"""
        return self.search_and_play(artist_name, search_type="artist")
    
    def play_song(self, song_name):
        """Reproduce una canción específica"""
        return self.search_and_play(song_name, search_type="song")
    
    def play_playlist(self, playlist_name):
        """Reproduce una playlist específica"""
        return self.search_and_play(playlist_name, search_type="playlist")
    
    def play_album(self, album_name):
        """Reproduce un álbum específico"""
        return self.search_and_play(album_name, search_type="album")
    
    def control_playback(self, action):
        """
        Controla la reproducción de Spotify
        
        Args:
            action: "play", "pause", "next", "previous", "shuffle", "repeat"
        
        Returns:
            str: Mensaje de confirmación
        """
        try:
            if not self.ensure_spotify_open():
                return "Spotify no está abierto"
            
            # Activar ventana de Spotify
            pyautogui.hotkey('alt', 'tab')
            time.sleep(0.3)
            
            action_map = {
                "play": 'space',
                "pause": 'space',
                "next": ('ctrl', 'right'),
                "previous": ('ctrl', 'left'),
                "siguiente": ('ctrl', 'right'),
                "anterior": ('ctrl', 'left'),
                "shuffle": ('ctrl', 's'),
                "repetir": ('ctrl', 'r'),
                "repeat": ('ctrl', 'r'),
            }
            
            action_lower = action.lower()
            if action_lower in action_map:
                key = action_map[action_lower]
                if isinstance(key, tuple):
                    pyautogui.hotkey(*key)
                else:
                    pyautogui.press(key)
                
                action_names = {
                    "play": "Reproduciendo",
                    "pause": "Pausado",
                    "next": "Siguiente canción",
                    "previous": "Canción anterior",
                    "siguiente": "Siguiente canción",
                    "anterior": "Canción anterior",
                    "shuffle": "Modo aleatorio",
                    "repetir": "Repetir",
                    "repeat": "Repetir",
                }
                return action_names.get(action_lower, f"Acción {action} ejecutada")
            else:
                return f"Acción desconocida: {action}"
                
        except Exception as e:
            return f"Error al controlar reproducción: {str(e)}"
    
    def set_volume_spotify(self, level):
        """
        Ajusta el volumen en Spotify (no el volumen del sistema)
        
        Args:
            level: Nivel de volumen (0-100)
        """
        try:
            if not self.ensure_spotify_open():
                return "Spotify no está abierto"
            
            # Activar ventana de Spotify
            pyautogui.hotkey('alt', 'tab')
            time.sleep(0.3)
            
            # Spotify usa Ctrl+Shift+Up/Down para volumen
            # O podemos usar las teclas de volumen del sistema
            # Por ahora, usaremos el control del sistema
            return "Usa el control de volumen del sistema"
            
        except Exception as e:
            return f"Error: {str(e)}"

