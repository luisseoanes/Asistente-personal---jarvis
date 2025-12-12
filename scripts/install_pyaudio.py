"""
Script para instalar PyAudio en Windows
Intenta diferentes métodos automáticamente
"""
import sys
import subprocess
import platform
import urllib.request
import os
import io

# Configurar encoding para Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

def check_pyaudio():
    """Verifica si PyAudio está instalado"""
    try:
        import pyaudio
        print("[OK] PyAudio ya esta instalado!")
        return True
    except ImportError:
        return False

def get_python_version():
    """Obtiene la versión de Python"""
    version = sys.version_info
    return f"{version.major}{version.minor}"

def get_architecture():
    """Obtiene la arquitectura (32 o 64 bit)"""
    return platform.architecture()[0]

def try_pip_install():
    """Intenta instalar con pip normal"""
    print("\n[INFO] Intentando instalar con pip...")
    try:
        result = subprocess.run([sys.executable, "-m", "pip", "install", "pyaudio"], 
                      capture_output=True, text=True)
        if result.returncode == 0:
            print("[OK] Instalado con pip!")
            return True
        else:
            print(f"[ERROR] {result.stderr}")
            return False
    except Exception as e:
        print(f"[ERROR] {e}")
        return False

def try_conda_install():
    """Intenta instalar con conda"""
    print("\n[INFO] Intentando instalar con conda...")
    try:
        result = subprocess.run(["conda", "install", "-c", "conda-forge", "pyaudio", "-y"],
                      capture_output=True, text=True)
        if result.returncode == 0:
            print("[OK] Instalado con conda!")
            return True
        else:
            print("[ERROR] Conda no disponible o error en instalacion")
            return False
    except FileNotFoundError:
        print("[INFO] Conda no disponible")
        return False
    except Exception as e:
        print(f"[ERROR] {e}")
        return False

def download_wheel_url():
    """Genera la URL del wheel basado en la versión de Python"""
    python_version = get_python_version()
    arch = "win_amd64" if get_architecture() == "64bit" else "win32"
    
    # Versiones comunes de PyAudio
    pyaudio_version = "0.2.14"
    
    # URL base (puede necesitar ajuste)
    base_url = "https://download.lfd.uci.edu/pythonlibs/archived/"
    filename = f"PyAudio-{pyaudio_version}-cp{python_version}-cp{python_version}-{arch}.whl"
    
    return base_url + filename, filename

def try_wheel_install():
    """Intenta descargar e instalar wheel"""
    print("\n[INFO] Intentando descargar wheel precompilado...")
    
    url, filename = download_wheel_url()
    print(f"URL: {url}")
    
    try:
        print("Descargando...")
        urllib.request.urlretrieve(url, filename)
        print("Instalando...")
        result = subprocess.run([sys.executable, "-m", "pip", "install", filename], 
                      capture_output=True, text=True)
        if result.returncode == 0:
            os.remove(filename)  # Limpiar
            print("[OK] Instalado desde wheel!")
            return True
        else:
            print(f"[ERROR] {result.stderr}")
            if os.path.exists(filename):
                os.remove(filename)
            return False
    except Exception as e:
        print(f"[ERROR] Error descargando/instalando wheel: {e}")
        if os.path.exists(filename):
            os.remove(filename)
        return False

def main():
    print("="*60)
    print("Instalador de PyAudio para Windows")
    print("="*60)
    
    # Verificar si ya está instalado
    if check_pyaudio():
        return
    
    print(f"\nPython: {sys.version}")
    print(f"Arquitectura: {get_architecture()}")
    print(f"Versión: {get_python_version()}")
    
    # Métodos en orden de preferencia
    methods = [
        ("pip normal", try_pip_install),
        ("conda", try_conda_install),
        ("wheel precompilado", try_wheel_install),
    ]
    
    for method_name, method_func in methods:
        print(f"\n--- Intentando metodo: {method_name} ---")
        if method_func():
            if check_pyaudio():
                print("\n[OK] PyAudio instalado correctamente!")
                return
    
    # Si todos fallan, dar instrucciones manuales
    print("\n" + "="*60)
    print("[ERROR] No se pudo instalar automaticamente")
    print("="*60)
    print("\nInstrucciones manuales:")
    print("\n1. Ve a: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio")
    print(f"2. Busca: PyAudio para Python {get_python_version()} ({get_architecture()})")
    print("3. Descarga el archivo .whl")
    print("4. Instala con: pip install ruta/al/archivo.whl")
    print("\nO consulta INSTALL_PYAUDIO.md para más opciones.")

if __name__ == "__main__":
    main()

