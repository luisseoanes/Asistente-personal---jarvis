"""
Módulo para control del sistema (volumen, brillo, etc.)
"""
import platform
import subprocess
import time

# Importar pyautogui para control de volumen en Windows
try:
    import pyautogui
    PYAUTOGUI_AVAILABLE = True
except ImportError:
    PYAUTOGUI_AVAILABLE = False

class SystemControl:
    """Controla funciones del sistema operativo"""
    
    def __init__(self):
        self.system = platform.system().lower()
        if PYAUTOGUI_AVAILABLE:
            pyautogui.FAILSAFE = False
    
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
                # Usar pyautogui (más confiable que PowerShell)
                if PYAUTOGUI_AVAILABLE:
                    try:
                        # Obtener volumen actual primero
                        current = self.get_volume()
                        if current is None:
                            # Si no podemos obtener el volumen, usar aproximación
                            # Asumir que está en 50% y ajustar
                            if level < 50:
                                # Bajar desde 50%
                                steps = (50 - level) // 2
                                for _ in range(min(25, steps)):
                                    pyautogui.press('volumedown')
                                    time.sleep(0.02)
                            else:
                                # Subir desde 50%
                                steps = (level - 50) // 2
                                for _ in range(min(25, steps)):
                                    pyautogui.press('volumeup')
                                    time.sleep(0.02)
                            return f"Volumen ajustado aproximadamente al {level}%"
                        
                        # Calcular diferencia
                        diff = level - current
                        if abs(diff) < 2:
                            # Ya está cerca del nivel deseado
                            return f"Volumen está al {level}%"
                        
                        # Usar teclas de volumen del sistema
                        # Cada tecla cambia aproximadamente 2-3%
                        if diff > 0:
                            # Subir volumen
                            steps = min(50, abs(diff) // 2)  # Máximo 50 pasos
                            for _ in range(steps):
                                pyautogui.press('volumeup')
                                time.sleep(0.02)
                        else:
                            # Bajar volumen
                            steps = min(50, abs(diff) // 2)
                            for _ in range(steps):
                                pyautogui.press('volumedown')
                                time.sleep(0.02)
                        
                        return f"Volumen establecido al {level}%"
                    except Exception as e:
                        return f"Error al cambiar volumen con pyautogui: {str(e)}"
                else:
                    return "Error: pyautogui no está disponible. Instala con: pip install pyautogui"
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
                # Método 1: Intentar con AudioEndpointVolume (más confiable)
                try:
                    ps_command = """
Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public class Audio {
    [DllImport("ole32.dll")]
    public static extern int CoCreateInstance([MarshalAs(UnmanagedType.LPStruct)] Guid rclsid, IntPtr pUnkOuter, uint dwClsContext, [MarshalAs(UnmanagedType.LPStruct)] Guid riid, out IntPtr ppv);
    [DllImport("ole32.dll")]
    public static extern int CoInitialize(IntPtr pvReserved);
    [DllImport("ole32.dll")]
    public static extern void CoUninitialize();
}
'@
$MMDeviceEnumerator = New-Object -ComObject MMDeviceEnumerator
$DefaultDevice = $MMDeviceEnumerator.GetDefaultAudioEndpoint(0, 0)
$EndpointVolume = $DefaultDevice.AudioEndpointVolume
[Math]::Round($EndpointVolume.MasterVolumeLevelScalar * 100)
"""
                    result = subprocess.run(
                        ["powershell", "-Command", ps_command],
                        capture_output=True,
                        text=True,
                        timeout=3
                    )
                    if result.returncode == 0 and result.stdout.strip():
                        return int(float(result.stdout.strip()))
                except Exception as e:
                    print(f"[WARN] Error obteniendo volumen con AudioEndpointVolume: {e}")
                
                # Método 2: Fallback con Shell.Application
                try:
                    ps_command = "[Math]::Round((New-Object -ComObject Shell.Application).ApplicationVolume * 100)"
                    result = subprocess.run(
                        ["powershell", "-Command", ps_command],
                        capture_output=True,
                        text=True,
                        timeout=3
                    )
                    if result.returncode == 0 and result.stdout.strip():
                        return int(float(result.stdout.strip()))
                except Exception as e:
                    print(f"[WARN] Error obteniendo volumen con Shell.Application: {e}")
                
                # Si ambos fallan, retornar None
                return None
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
                # Método 1: Usar pyautogui (más confiable)
                if PYAUTOGUI_AVAILABLE:
                    try:
                        pyautogui.press('volumemute')
                        time.sleep(0.1)
                        return "Sistema silenciado"
                    except Exception as e:
                        print(f"[WARN] Error con pyautogui para mute: {e}")
                
                # Método 2: PowerShell
                try:
                    ps_command = """
Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public class Audio {
    [DllImport("user32.dll")]
    public static extern void keybd_event(byte bVk, byte bScan, int dwFlags, int dwExtraInfo);
    public const int KEYEVENTF_KEYUP = 0x0002;
    public const int VK_VOLUME_MUTE = 0xAD;
}
'@
Add-Type -TypeDefinition $code
[Audio]::keybd_event([Audio]::VK_VOLUME_MUTE, 0, 0, 0)
[Audio]::keybd_event([Audio]::VK_VOLUME_MUTE, 0, [Audio]::KEYEVENTF_KEYUP, 0)
"""
                    subprocess.run(
                        ["powershell", "-Command", ps_command],
                        capture_output=True,
                        timeout=3
                    )
                    return "Sistema silenciado"
                except Exception as e:
                    print(f"[WARN] Error con PowerShell para mute: {e}")
                    return "Error al silenciar. Usa la tecla de mute del teclado."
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
                # Método 1: Usar pyautogui (más confiable)
                if PYAUTOGUI_AVAILABLE:
                    try:
                        # Presionar mute para quitar silencio
                        pyautogui.press('volumemute')
                        time.sleep(0.1)
                        # Si el volumen está muy bajo, subirlo un poco
                        current = self.get_volume()
                        if current is not None and current < 10:
                            for _ in range(5):
                                pyautogui.press('volumeup')
                                time.sleep(0.02)
                        return "Sistema activado"
                    except Exception as e:
                        print(f"[WARN] Error con pyautogui para unmute: {e}")
                
                # Método 2: PowerShell
                try:
                    ps_command = """
Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public class Audio {
    [DllImport("user32.dll")]
    public static extern void keybd_event(byte bVk, byte bScan, int dwFlags, int dwExtraInfo);
    public const int KEYEVENTF_KEYUP = 0x0002;
    public const int VK_VOLUME_MUTE = 0xAD;
    public const int VK_VOLUME_UP = 0xAF;
}
'@
Add-Type -TypeDefinition $code
[Audio]::keybd_event([Audio]::VK_VOLUME_MUTE, 0, 0, 0)
[Audio]::keybd_event([Audio]::VK_VOLUME_MUTE, 0, [Audio]::KEYEVENTF_KEYUP, 0)
Start-Sleep -Milliseconds 100
for ($i = 0; $i -lt 5; $i++) {{
    [Audio]::keybd_event([Audio]::VK_VOLUME_UP, 0, 0, 0)
    [Audio]::keybd_event([Audio]::VK_VOLUME_UP, 0, [Audio]::KEYEVENTF_KEYUP, 0)
    Start-Sleep -Milliseconds 20
}}
"""
                    subprocess.run(
                        ["powershell", "-Command", ps_command],
                        capture_output=True,
                        timeout=3
                    )
                    return "Sistema activado"
                except Exception as e:
                    print(f"[WARN] Error con PowerShell para unmute: {e}")
                    return "Error al activar sonido. Usa la tecla de mute del teclado."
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

