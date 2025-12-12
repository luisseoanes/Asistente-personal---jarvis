"""
Módulo para control del sistema (volumen, brillo, etc.)
"""
import platform
import subprocess

class SystemControl:
    """Controla funciones del sistema operativo"""
    
    def __init__(self):
        self.system = platform.system().lower()
    
    def set_volume(self, level):
        """
        Establece el volumen del sistema
        
        Args:
            level: Nivel de volumen (0-100)
        
        Returns:
            str: Mensaje de confirmación
        """
        try:
            level = max(0, min(100, int(level)))
            
            if self.system == "windows":
                # Usar PowerShell para cambiar volumen en Windows
                ps_command = f"(New-Object -ComObject Shell.Application).ApplicationVolume = {level / 100.0}"
                subprocess.run(
                    ["powershell", "-Command", ps_command],
                    capture_output=True,
                    check=True
                )
                return f"Volumen establecido al {level}%"
            elif self.system == "linux":
                # Usar amixer o pactl en Linux
                try:
                    subprocess.run(
                        ["amixer", "sset", "Master", f"{level}%"],
                        capture_output=True,
                        check=True
                    )
                except:
                    subprocess.run(
                        ["pactl", "set-sink-volume", "@DEFAULT_SINK@", f"{level}%"],
                        capture_output=True,
                        check=True
                    )
                return f"Volumen establecido al {level}%"
            elif self.system == "darwin":
                # macOS
                subprocess.run(
                    ["osascript", "-e", f"set volume output volume {level}"],
                    capture_output=True,
                    check=True
                )
                return f"Volumen establecido al {level}%"
        except Exception as e:
            return f"Error al cambiar volumen: {str(e)}"
    
    def get_volume(self):
        """Obtiene el volumen actual del sistema"""
        try:
            if self.system == "windows":
                ps_command = "[Math]::Round((New-Object -ComObject Shell.Application).ApplicationVolume * 100)"
                result = subprocess.run(
                    ["powershell", "-Command", ps_command],
                    capture_output=True,
                    text=True,
                    check=True
                )
                return int(result.stdout.strip())
            elif self.system == "linux":
                try:
                    result = subprocess.run(
                        ["amixer", "get", "Master"],
                        capture_output=True,
                        text=True,
                        check=True
                    )
                    # Parsear salida de amixer
                    for line in result.stdout.split('\n'):
                        if '%' in line:
                            # Extraer porcentaje
                            import re
                            match = re.search(r'(\d+)%', line)
                            if match:
                                return int(match.group(1))
                except:
                    result = subprocess.run(
                        ["pactl", "get-sink-volume", "@DEFAULT_SINK@"],
                        capture_output=True,
                        text=True,
                        check=True
                    )
                    # Parsear salida de pactl
                    import re
                    match = re.search(r'(\d+)%', result.stdout)
                    if match:
                        return int(match.group(1))
            elif self.system == "darwin":
                result = subprocess.run(
                    ["osascript", "-e", "output volume of (get volume settings)"],
                    capture_output=True,
                    text=True,
                    check=True
                )
                return int(result.stdout.strip())
        except Exception as e:
            return None
    
    def volume_up(self, amount=10):
        """Sube el volumen"""
        current = self.get_volume()
        if current is not None:
            new_level = min(100, current + amount)
            return self.set_volume(new_level)
        return "No pude obtener el volumen actual"
    
    def volume_down(self, amount=10):
        """Baja el volumen"""
        current = self.get_volume()
        if current is not None:
            new_level = max(0, current - amount)
            return self.set_volume(new_level)
        return "No pude obtener el volumen actual"
    
    def mute(self):
        """Silencia el sistema"""
        try:
            if self.system == "windows":
                subprocess.run(
                    ["powershell", "-Command", "(New-Object -ComObject Shell.Application).ApplicationVolume = 0"],
                    capture_output=True,
                    check=True
                )
            elif self.system == "linux":
                try:
                    subprocess.run(["amixer", "sset", "Master", "mute"], capture_output=True, check=True)
                except:
                    subprocess.run(["pactl", "set-sink-mute", "@DEFAULT_SINK@", "1"], capture_output=True, check=True)
            elif self.system == "darwin":
                subprocess.run(["osascript", "-e", "set volume output volume 0"], capture_output=True, check=True)
            return "Sistema silenciado"
        except Exception as e:
            return f"Error al silenciar: {str(e)}"
    
    def unmute(self):
        """Quita el silencio"""
        try:
            if self.system == "windows":
                # Restaurar a 50% por defecto
                subprocess.run(
                    ["powershell", "-Command", "(New-Object -ComObject Shell.Application).ApplicationVolume = 0.5"],
                    capture_output=True,
                    check=True
                )
            elif self.system == "linux":
                try:
                    subprocess.run(["amixer", "sset", "Master", "unmute"], capture_output=True, check=True)
                except:
                    subprocess.run(["pactl", "set-sink-mute", "@DEFAULT_SINK@", "0"], capture_output=True, check=True)
            elif self.system == "darwin":
                subprocess.run(["osascript", "-e", "set volume output volume 50"], capture_output=True, check=True)
            return "Sistema activado"
        except Exception as e:
            return f"Error al activar sonido: {str(e)}"

