"""
Punto de Entrada Principal - Proyecto Criptografía RSA
=====================================================

Este script sirve como punto de entrada principal al proyecto,
ofreciendo un menú interactivo para acceder a todas las funcionalidades
y demostraciones disponibles.

Autor: Proyecto Académico - Criptografía de Clave Pública
"""

import os
import sys
from datetime import datetime

def mostrar_banner():
    """
    Muestra el banner de bienvenida del proyecto
    """
    print("="*70)
    print("🔐 PROYECTO ACADÉMICO: CRIPTOGRAFÍA DE CLAVE PÚBLICA")
    print("🔑 Implementación Educativa del Algoritmo RSA")
    print("="*70)
    print(f"📅 Sesión iniciada: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"🐍 Python: {sys.version.split()[0]}")
    print("👨‍💻 Proyecto Académico - Universidad")
    print("="*70)

def mostrar_menu_principal():
    """
    Muestra el menú principal con todas las opciones disponibles
    """
    print(f"\n📋 MENÚ PRINCIPAL - SELECCIONA UNA OPCIÓN")
    print("-" * 50)
    
    opciones = [
        ("1", "🔑 Gestión de Llaves RSA", "key_manager.py"),
        ("2", "🔐 Cifrado y Descifrado", "encryption.py"),
        ("3", "✍️ Firmas Digitales", "digital_signature.py"),
        ("4", "🏢 Caso Práctico Empresarial", "enterprise_case_study.py"),
        ("5", "📚 Ejemplos Educativos Interactivos", "educational_examples.py"),
        ("6", "🧪 Ejecutar Todas las Demos", None),
        ("7", "📖 Ver Documentación", None),
        ("8", "🔍 Información del Sistema", None),
        ("0", "🚪 Salir", None)
    ]
    
    for num, desc, _ in opciones:
        print(f"   {num}. {desc}")
    
    return opciones

def ejecutar_modulo(archivo):
    """
    Ejecuta un módulo específico del proyecto
    
    Args:
        archivo (str): Nombre del archivo Python a ejecutar
    """
    if not archivo:
        return
        
    if not os.path.exists(archivo):
        print(f"❌ Error: El archivo '{archivo}' no se encuentra.")
        return
    
    print(f"\n🚀 Ejecutando: {archivo}")
    print("-" * 40)
    
    try:
        # Ejecutar el módulo
        os.system(f'python "{archivo}"')
    except Exception as e:
        print(f"❌ Error al ejecutar {archivo}: {e}")
    
    input(f"\n⏸️ Presiona Enter para regresar al menú principal...")

def ejecutar_todas_las_demos():
    """
    Ejecuta todas las demostraciones en secuencia
    """
    print(f"\n🎬 EJECUTANDO TODAS LAS DEMOSTRACIONES")
    print("="*50)
    
    demos = [
        ("🔑 Gestión de Llaves", "key_manager.py"),
        ("🔐 Cifrado y Descifrado", "encryption.py"), 
        ("✍️ Firmas Digitales", "digital_signature.py"),
        ("🏢 Caso Empresarial", "enterprise_case_study.py")
    ]
    
    for i, (nombre, archivo) in enumerate(demos, 1):
        print(f"\n📍 Demo {i}/{len(demos)}: {nombre}")
        print("-" * 30)
        
        if os.path.exists(archivo):
            try:
                os.system(f'python "{archivo}"')
            except Exception as e:
                print(f"❌ Error en {archivo}: {e}")
        else:
            print(f"⚠️ Archivo {archivo} no encontrado")
        
        if i < len(demos):
            input(f"\n⏸️ Presiona Enter para continuar con la siguiente demo...")
    
    print(f"\n🎯 ¡Todas las demostraciones completadas!")
    input(f"⏸️ Presiona Enter para regresar al menú principal...")

def mostrar_documentacion():
    """
    Muestra información sobre la documentación disponible
    """
    print(f"\n📖 DOCUMENTACIÓN DISPONIBLE")
    print("="*40)
    
    docs = [
        ("📖 README.md", "Documentación completa del proyecto"),
        ("🔑 key_manager.py", "Documentación de gestión de llaves"),
        ("🔐 encryption.py", "Documentación de cifrado/descifrado"),
        ("✍️ digital_signature.py", "Documentación de firmas digitales"),
        ("🏢 enterprise_case_study.py", "Documentación del caso empresarial"),
        ("📚 educational_examples.py", "Documentación de ejemplos educativos")
    ]
    
    print(f"\n📚 Archivos de documentación:")
    for archivo, descripcion in docs:
        if os.path.exists(archivo.split()[1] if " " in archivo else archivo):
            print(f"   ✅ {archivo}")
            print(f"      {descripcion}")
        else:
            print(f"   ❌ {archivo} (no encontrado)")
    
    print(f"\n💡 Para ver documentación detallada:")
    print(f"   • Abre README.md en tu editor favorito")
    print(f"   • Lee los comentarios en los archivos .py")
    print(f"   • Ejecuta los ejemplos educativos (opción 5)")
    
    input(f"\n⏸️ Presiona Enter para regresar al menú principal...")

def mostrar_info_sistema():
    """
    Muestra información del sistema y verificaciones
    """
    print(f"\n🔍 INFORMACIÓN DEL SISTEMA")
    print("="*40)
    
    # Información de Python
    print(f"🐍 Python:")
    print(f"   Versión: {sys.version.split()[0]}")
    print(f"   Ejecutable: {sys.executable}")
    
    # Verificar dependencias
    print(f"\n📦 Dependencias:")
    
    dependencias = ['cryptography', 'json', 'os', 'datetime', 'base64', 'hashlib']
    
    for dep in dependencias:
        try:
            __import__(dep)
            print(f"   ✅ {dep}: Disponible")
        except ImportError:
            print(f"   ❌ {dep}: No disponible")
    
    # Verificar archivos del proyecto
    print(f"\n📁 Archivos del proyecto:")
    
    archivos_proyecto = [
        'key_manager.py',
        'encryption.py', 
        'digital_signature.py',
        'enterprise_case_study.py',
        'educational_examples.py',
        'README.md'
    ]
    
    for archivo in archivos_proyecto:
        if os.path.exists(archivo):
            size = os.path.getsize(archivo)
            print(f"   ✅ {archivo} ({size:,} bytes)")
        else:
            print(f"   ❌ {archivo} (no encontrado)")
    
    # Verificar directorios
    print(f"\n📂 Directorios:")
    
    dirs = ['keys', 'logs']
    for dir_name in dirs:
        if os.path.exists(dir_name):
            files = len(os.listdir(dir_name))
            print(f"   ✅ {dir_name}/ ({files} archivos)")
        else:
            print(f"   ➖ {dir_name}/ (se creará automáticamente)")
    
    # Test rápido de RSA
    print(f"\n🧪 Test rápido de RSA:")
    try:
        from cryptography.hazmat.primitives.asymmetric import rsa
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )
        print(f"   ✅ Generación de llaves RSA: Funcional")
        print(f"   ✅ Tamaño de llave: {private_key.key_size} bits")
    except Exception as e:
        print(f"   ❌ Error en RSA: {e}")
    
    input(f"\n⏸️ Presiona Enter para regresar al menú principal...")

def main():
    """
    Función principal que maneja el menú interactivo
    """
    mostrar_banner()
    
    print(f"""
🎯 BIENVENIDO AL PROYECTO DE CRIPTOGRAFÍA RSA

Este proyecto educativo te permitirá aprender y experimentar con:
• Generación de llaves públicas y privadas RSA
• Cifrado y descifrado de mensajes
• Creación y verificación de firmas digitales  
• Casos prácticos de comunicación segura
• Comparaciones con criptografía simétrica

¡Selecciona una opción del menú para comenzar!
    """)
    
    while True:
        try:
            opciones = mostrar_menu_principal()
            
            eleccion = input(f"\n🔸 Ingresa tu elección (0-8): ").strip()
            
            if eleccion == "0":
                print(f"\n👋 ¡Gracias por usar el proyecto de Criptografía RSA!")
                print(f"🎓 Esperamos que hayas aprendido mucho sobre seguridad criptográfica")
                print(f"📚 No olvides revisar el README.md para más información")
                break
                
            elif eleccion == "1":
                ejecutar_modulo("key_manager.py")
            elif eleccion == "2":
                ejecutar_modulo("encryption.py")
            elif eleccion == "3":
                ejecutar_modulo("digital_signature.py")
            elif eleccion == "4":
                ejecutar_modulo("enterprise_case_study.py")
            elif eleccion == "5":
                ejecutar_modulo("educational_examples.py")
            elif eleccion == "6":
                ejecutar_todas_las_demos()
            elif eleccion == "7":
                mostrar_documentacion()
            elif eleccion == "8":
                mostrar_info_sistema()
            else:
                print(f"\n❌ Opción no válida. Por favor, selecciona un número del 0 al 8.")
                
        except KeyboardInterrupt:
            print(f"\n\n👋 ¡Hasta la vista!")
            print(f"🔐 Mantén tus llaves privadas seguras 😉")
            break
        except Exception as e:
            print(f"\n❌ Error inesperado: {e}")
            print(f"🔄 Intentando continuar...")

if __name__ == "__main__":
    main()