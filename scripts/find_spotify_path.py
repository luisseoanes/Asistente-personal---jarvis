"""
Script para encontrar la ruta de Spotify en Windows
Ayuda a configurar la ruta exacta para abrir más rápido
"""
import os
import subprocess
import platform
import sys
import io

# Configurar encoding para Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

def find_spotify_windows():
    """Busca Spotify en Windows"""
    paths_to_check = [
        # Ruta más común de Spotify
        os.path.expanduser("~/AppData/Roaming/Spotify/Spotify.exe"),
        # Otras rutas comunes
        "C:\\Users\\{}\\AppData\\Roaming\\Spotify\\Spotify.exe".format(os.getenv('USERNAME', '')),
        "C:\\Program Files\\Spotify\\Spotify.exe",
        "C:\\Program Files (x86)\\Spotify\\Spotify.exe",
        os.path.join(os.getenv('LOCALAPPDATA', ''), "Spotify", "Spotify.exe"),
    ]
    
    # Buscar en PATH
    try:
        result = subprocess.run(["where", "spotify"], capture_output=True, text=True, timeout=2)
        if result.returncode == 0 and result.stdout.strip():
            path = result.stdout.strip().split('\n')[0]
            if os.path.exists(path):
                return path
    except:
        pass
    
    # Buscar en registro de Windows
    try:
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\Spotify.exe") as key:
                path = winreg.QueryValue(key, None)
                if path and os.path.exists(path):
                    return path
        except:
            pass
        
        try:
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\Spotify.exe") as key:
                path = winreg.QueryValue(key, None)
                if path and os.path.exists(path):
                    return path
        except:
            pass
    except ImportError:
        pass
    
    # Verificar rutas comunes
    for path in paths_to_check:
        if os.path.exists(path):
            return path
    
    return None

def main():
    print("="*60)
    print("Buscador de Ruta de Spotify")
    print("="*60)
    print()
    
    if platform.system() != "Windows":
        print("Este script solo funciona en Windows")
        return
    
    print("Buscando Spotify...")
    spotify_path = find_spotify_windows()
    
    if spotify_path:
        print(f"\n[OK] Spotify encontrado!")
        print(f"Ruta: {spotify_path}")
        print()
        print("Para configurar esta ruta en Jarvis:")
        print("1. Abre config/config.json")
        print("2. Busca la seccion 'spotify' en 'commands'")
        print("3. Cambia la ruta de 'windows' a:")
        print(f'   "windows": "{spotify_path}"')
        print()
        print("O copia y pega esto en config.json:")
        print(f'      "windows": "{spotify_path.replace(chr(92), chr(92)+chr(92))}"')
    else:
        print("\n[ERROR] No se encontro Spotify")
        print("\nPosibles soluciones:")
        print("1. Asegurate de que Spotify este instalado")
        print("2. Agrega Spotify al PATH del sistema")
        print("3. Configura manualmente la ruta en config/config.json")
        print("\nRutas comunes donde buscar:")
        print("- %APPDATA%\\Spotify\\Spotify.exe")
        print("- C:\\Program Files\\Spotify\\Spotify.exe")

if __name__ == "__main__":
    main()

