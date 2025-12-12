"""
Script para encontrar rutas de aplicaciones comunes en Windows
Ayuda a configurar rutas exactas para abrir más rápido
"""
import os
import subprocess
import platform
import sys
import io
import json

# Configurar encoding para Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Importar winreg solo en Windows
try:
    import winreg
except ImportError:
    winreg = None

def find_in_path(app_name):
    """Busca aplicación en PATH"""
    try:
        result = subprocess.run(["where", app_name], capture_output=True, text=True, timeout=2)
        if result.returncode == 0 and result.stdout.strip():
            path = result.stdout.strip().split('\n')[0]
            if os.path.exists(path):
                return path
    except:
        pass
    return None

def find_in_registry(app_name):
    """Busca aplicación en registro de Windows"""
    if not winreg:
        return None
    
    registry_paths = [
        (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths"),
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths"),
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
    
    return None

def find_app(app_name, common_paths):
    """Busca una aplicación usando múltiples métodos"""
    # 1. Buscar en PATH
    path = find_in_path(app_name)
    if path:
        return path
    
    # 2. Buscar en registro
    path = find_in_registry(app_name)
    if path:
        return path
    
    # 3. Verificar rutas comunes
    for common_path in common_paths:
        expanded_path = os.path.expanduser(common_path) if '~' in common_path else common_path
        expanded_path = expanded_path.replace('%USERNAME%', os.getenv('USERNAME', ''))
        if os.path.exists(expanded_path):
            return expanded_path
    
    return None

def find_all_apps():
    """Busca todas las aplicaciones comunes"""
    apps = {
        "obsidian": {
            "name": "Obsidian",
            "exe": "Obsidian.exe",
            "common_paths": [
                os.path.expanduser("~/AppData/Local/Programs/obsidian/Obsidian.exe"),
                "C:\\Users\\{}\\AppData\\Local\\Programs\\obsidian\\Obsidian.exe".format(os.getenv('USERNAME', '')),
                "C:\\Program Files\\Obsidian\\Obsidian.exe",
                "C:\\Program Files (x86)\\Obsidian\\Obsidian.exe",
            ]
        },
        "msedge": {
            "name": "Microsoft Edge",
            "exe": "msedge.exe",
            "common_paths": [
                "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
                "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe",
            ]
        },
        "code": {
            "name": "Visual Studio Code",
            "exe": "code.exe",
            "common_paths": [
                os.path.expanduser("~/AppData/Local/Programs/Microsoft VS Code/Code.exe"),
                "C:\\Users\\{}\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe".format(os.getenv('USERNAME', '')),
                "C:\\Program Files\\Microsoft VS Code\\Code.exe",
                "C:\\Program Files (x86)\\Microsoft VS Code\\Code.exe",
            ]
        },
        "spotify": {
            "name": "Spotify",
            "exe": "Spotify.exe",
            "common_paths": [
                os.path.expanduser("~/AppData/Roaming/Spotify/Spotify.exe"),
                "C:\\Users\\{}\\AppData\\Roaming\\Spotify\\Spotify.exe".format(os.getenv('USERNAME', '')),
            ]
        },
        "discord": {
            "name": "Discord",
            "exe": "Discord.exe",
            "common_paths": [
                os.path.expanduser("~/AppData/Local/Discord/app-*/Discord.exe"),
                "C:\\Users\\{}\\AppData\\Local\\Discord\\Update.exe".format(os.getenv('USERNAME', '')),
                "C:\\Users\\{}\\AppData\\Roaming\\Discord\\Discord.exe".format(os.getenv('USERNAME', '')),
            ]
        },
    }
    
    results = {}
    
    for app_key, app_info in apps.items():
        print(f"Buscando {app_info['name']}...")
        path = find_app(app_info['exe'], app_info['common_paths'])
        
        if path:
            results[app_key] = path
            print(f"  [OK] Encontrado: {path}")
        else:
            print(f"  [NO ENCONTRADO]")
    
    return results

def update_config(results):
    """Actualiza config.json con las rutas encontradas"""
    config_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config", "config.json")
    
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
    except:
        print(f"[ERROR] No se pudo leer {config_path}")
        return
    
    # Mapeo de nombres
    app_mapping = {
        "obsidian": "obsidian",
        "msedge": "edge",
        "code": "vscode",
        "spotify": "spotify",
        "discord": "discord",
    }
    
    updated = False
    
    for app_key, path in results.items():
        config_key = app_mapping.get(app_key)
        if config_key and config_key in config.get("commands", {}):
            old_path = config["commands"][config_key].get("paths", {}).get("windows", "")
            if old_path != path:
                if "paths" not in config["commands"][config_key]:
                    config["commands"][config_key]["paths"] = {}
                config["commands"][config_key]["paths"]["windows"] = path.replace("\\", "\\\\")
                updated = True
                print(f"  [ACTUALIZADO] {config_key}: {path}")
    
    if updated:
        try:
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
            print(f"\n[OK] Config actualizado en {config_path}")
        except Exception as e:
            print(f"[ERROR] No se pudo escribir config: {e}")
    else:
        print("\n[INFO] No se encontraron cambios necesarios")

def main():
    print("="*60)
    print("Buscador de Rutas de Aplicaciones")
    print("="*60)
    print()
    
    if platform.system() != "Windows":
        print("Este script solo funciona en Windows")
        return
    
    results = find_all_apps()
    
    print("\n" + "="*60)
    print("Resumen:")
    print("="*60)
    for app_key, path in results.items():
        print(f"  {app_key}: {path}")
    
    print("\n" + "="*60)
    response = input("¿Deseas actualizar config.json con estas rutas? (s/n): ")
    if response.lower() == 's':
        update_config(results)
    else:
        print("\nRutas encontradas (copia manualmente a config.json):")
        for app_key, path in results.items():
            print(f'  "{app_key}": "{path.replace(chr(92), chr(92)+chr(92))}"')

if __name__ == "__main__":
    main()

