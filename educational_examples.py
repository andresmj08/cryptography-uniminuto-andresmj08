"""
Ejemplos Educativos - Criptografía de Clave Pública
===================================================

Este módulo contiene ejemplos simples y educativos para entender
los conceptos fundamentales de la criptografía RSA.

Cada ejemplo está diseñado para ser ejecutado independientemente
y mostrar un concepto específico de forma clara y didáctica.

Autor: Proyecto Académico - Criptografía de Clave Pública
"""

import time
from key_manager import RSAKeyManager
from encryption import RSAEncryption
from digital_signature import DigitalSignature

def ejemplo_1_conceptos_basicos():
    """
    Ejemplo 1: Conceptos básicos de llaves pública y privada
    """
    print("\n" + "="*60)
    print("📚 EJEMPLO 1: CONCEPTOS BÁSICOS DE LLAVES RSA")
    print("="*60)
    
    print("""
🔑 CONCEPTOS FUNDAMENTALES:

1. CRIPTOGRAFÍA SIMÉTRICA vs ASIMÉTRICA:
   • Simétrica: Una sola llave para cifrar y descifrar
   • Asimétrica: Dos llaves relacionadas matemáticamente
   
2. PAR DE LLAVES RSA:
   • Llave Privada: NUNCA se comparte, solo el dueño la conoce
   • Llave Pública: Se puede compartir libremente
   
3. PROPIEDADES MATEMÁTICAS:
   • Lo que se cifra con la pública, solo se descifra con la privada
   • Lo que se cifra con la privada, solo se descifra con la pública
   
4. USOS PRINCIPALES:
   • Cifrado: Usar llave pública para cifrar (confidencialidad)
   • Firmas: Usar llave privada para firmar (autenticidad)
    """)
    
    # Demostración práctica
    print("🧪 DEMOSTRACIÓN PRÁCTICA:")
    print("-" * 30)
    
    print("Generando par de llaves RSA...")
    key_manager = RSAKeyManager()
    private_key, public_key = key_manager.generate_keys(2048)
    
    # Mostrar información de las llaves
    key_info = key_manager.get_key_info()
    
    print(f"\n📋 INFORMACIÓN DE LAS LLAVES:")
    print(f"   🔐 Llave Privada: {key_info['private_key']['key_size']} bits")
    print(f"   🔑 Llave Pública: {key_info['public_key']['key_size']} bits")
    print(f"   🛡️  Nivel de Seguridad: {key_info['private_key']['security_level']}")
    
    print(f"\n💡 PUNTOS CLAVE:")
    print(f"   • Ambas llaves tienen el mismo tamaño ({key_info['private_key']['key_size']} bits)")
    print(f"   • Están relacionadas matemáticamente pero son diferentes")
    print(f"   • La seguridad depende del tamaño (más bits = más seguridad)")
    print(f"   • RSA-2048 es el estándar actual recomendado")
    
    input("\n⏸️  Presiona Enter para continuar al siguiente concepto...")


def ejemplo_2_cifrado_basico():
    """
    Ejemplo 2: Cifrado y descifrado básico
    """
    print("\n" + "="*60)
    print("🔒 EJEMPLO 2: CIFRADO Y DESCIFRADO BÁSICO")
    print("="*60)
    
    print("""
🔐 PROCESO DE CIFRADO RSA:

1. PREPARACIÓN:
   • Alice quiere enviar un mensaje secreto a Bob
   • Alice necesita la llave pública de Bob
   • Bob guarda su llave privada en secreto
   
2. CIFRADO (por Alice):
   • Toma el mensaje original (texto plano)
   • Usa la llave PÚBLICA de Bob para cifrarlo
   • Resultado: mensaje cifrado (solo Bob puede leerlo)
   
3. DESCIFRADO (por Bob):
   • Recibe el mensaje cifrado
   • Usa su llave PRIVADA para descifrarlo  
   • Resultado: mensaje original recuperado
    """)
    
    # Demostración práctica
    print("🧪 DEMOSTRACIÓN PRÁCTICA:")
    print("-" * 30)
    
    # Simular Alice y Bob
    print("👤 Creando llaves para Alice y Bob...")
    
    alice_keys = RSAKeyManager()
    alice_keys.generate_keys(2048)
    print("   ✅ Alice tiene sus llaves")
    
    bob_keys = RSAKeyManager()
    bob_keys.generate_keys(2048)
    print("   ✅ Bob tiene sus llaves")
    
    # Alice quiere enviar un mensaje a Bob
    mensaje_secreto = "Hola Bob, esta información es confidencial: el código es 12345"
    
    print(f"\n📝 Alice quiere enviar: '{mensaje_secreto}'")
    print(f"📏 Longitud del mensaje: {len(mensaje_secreto)} caracteres")
    
    # Alice cifra con la llave pública de Bob
    print(f"\n🔐 Alice cifrando con la llave PÚBLICA de Bob...")
    alice_encryption = RSAEncryption(alice_keys)
    
    # Simular el intercambio de llave pública (en la vida real se haría por canales seguros)
    mensaje_cifrado = alice_encryption.encrypt_message(mensaje_secreto, bob_keys.public_key)
    
    print(f"✅ Mensaje cifrado exitosamente")
    print(f"📏 Tamaño del mensaje cifrado: {len(mensaje_cifrado)} caracteres (base64)")
    print(f"🔐 Mensaje cifrado (primeros 100 chars): {mensaje_cifrado[:100]}...")
    
    # Bob descifra con su llave privada
    print(f"\n🔓 Bob descifrando con su llave PRIVADA...")
    bob_encryption = RSAEncryption(bob_keys)
    mensaje_descifrado = bob_encryption.decrypt_message(mensaje_cifrado)
    
    print(f"✅ Mensaje descifrado: '{mensaje_descifrado}'")
    
    # Verificación
    if mensaje_secreto == mensaje_descifrado:
        print(f"\n🎯 ¡ÉXITO! El mensaje fue transmitido de forma segura")
        print(f"   • Solo Bob pudo descifrar el mensaje")
        print(f"   • Incluso si Alice pierde su llave privada, no afecta a Bob")
        print(f"   • Si alguien intercepta el mensaje cifrado, no puede leerlo")
    
    input("\n⏸️  Presiona Enter para continuar...")


def ejemplo_3_firmas_digitales():
    """
    Ejemplo 3: Firmas digitales para autenticidad
    """
    print("\n" + "="*60)
    print("✍️ EJEMPLO 3: FIRMAS DIGITALES PARA AUTENTICIDAD")
    print("="*60)
    
    print("""
📝 ¿QUÉ SON LAS FIRMAS DIGITALES?

Las firmas digitales resuelven 3 problemas fundamentales:

1. AUTENTICIDAD: ¿Realmente Alice envió este mensaje?
2. INTEGRIDAD: ¿El mensaje fue modificado durante la transmisión?
3. NO REPUDIO: ¿Puede Alice negar que envió el mensaje?

🔄 PROCESO DE FIRMA (opuesto al cifrado):

1. FIRMA (por Alice):
   • Alice toma su mensaje
   • Calcula el hash (resumen) del mensaje
   • Cifra el hash con su llave PRIVADA
   • Resultado: firma digital + mensaje original

2. VERIFICACIÓN (por cualquiera):
   • Calcula el hash del mensaje recibido
   • Descifra la firma usando la llave PÚBLICA de Alice
   • Compara ambos hashes
   • Si coinciden: mensaje auténtico e íntegro
    """)
    
    # Demostración práctica
    print("🧪 DEMOSTRACIÓN PRÁCTICA:")
    print("-" * 30)
    
    # Alice va a firmar un documento
    print("👤 Alice va a firmar un documento importante...")
    
    alice_keys = RSAKeyManager()
    alice_keys.generate_keys(2048)
    alice_signature = DigitalSignature(alice_keys)
    
    documento = "Certifico que el estudiante completó el curso de Criptografía con calificación de 95/100."
    
    print(f"\n📄 Documento a firmar:")
    print(f"   '{documento}'")
    
    # Alice firma el documento
    print(f"\n✍️  Alice firmando con su llave PRIVADA...")
    documento_firmado = alice_signature.sign_message(documento)
    
    print(f"✅ Documento firmado exitosamente")
    print(f"📅 Timestamp: {documento_firmado['timestamp']}")
    print(f"🔢 Hash del documento: {documento_firmado['content_hash'][:32]}...")
    
    # Simular verificación por Bob
    print(f"\n👤 Bob va a verificar la firma de Alice...")
    
    bob_keys = RSAKeyManager()
    bob_keys.generate_keys(2048)
    bob_signature = DigitalSignature(bob_keys)
    
    # Bob verifica usando la llave pública de Alice
    print(f"🔍 Bob verificando con la llave PÚBLICA de Alice...")
    es_valida = bob_signature.verify_signature(documento_firmado, alice_keys.public_key)
    
    if es_valida:
        print(f"✅ FIRMA VÁLIDA - El documento es auténtico")
        print(f"   • Alice realmente firmó este documento")
        print(f"   • El documento no fue modificado")
        print(f"   • Alice no puede negar haberlo firmado")
    
    # Demostrar qué pasa si el documento es modificado
    print(f"\n🔧 ¿Qué pasa si alguien modifica el documento?")
    
    documento_modificado = documento_firmado.copy()
    documento_modificado['message'] = documento + " [DOCUMENTO MODIFICADO MALICIOSAMENTE]"
    
    print(f"🔍 Verificando documento modificado...")
    es_valida_modificado = bob_signature.verify_signature(documento_modificado, alice_keys.public_key)
    
    if not es_valida_modificado:
        print(f"❌ FIRMA INVÁLIDA - ¡Modificación detectada!")
        print(f"   • El sistema detectó automáticamente la alteración")
        print(f"   • Esto demuestra la integridad de las firmas digitales")
    
    input("\n⏸️  Presiona Enter para continuar...")


def ejemplo_4_comunicacion_completa():
    """
    Ejemplo 4: Comunicación completa con cifrado y firmas
    """
    print("\n" + "="*60)
    print("🔐✍️ EJEMPLO 4: COMUNICACIÓN SEGURA COMPLETA")
    print("="*60)
    
    print("""
🛡️ SEGURIDAD TOTAL = CIFRADO + FIRMAS DIGITALES

En una comunicación completamente segura necesitamos:

1. CONFIDENCIALIDAD (cifrado):
   • Alice cifra con la llave pública de Bob
   • Solo Bob puede descifrar con su llave privada
   
2. AUTENTICIDAD + INTEGRIDAD (firma):
   • Alice firma con su llave privada
   • Bob verifica con la llave pública de Alice

🔄 PROCESO COMPLETO:
   Alice → [Firmar + Cifrar] → Mensaje Seguro → [Descifrar + Verificar] → Bob
    """)
    
    # Configurar Alice y Bob
    print("🧪 DEMOSTRACIÓN PRÁCTICA:")
    print("-" * 30)
    
    print("👤 Configurando Alice y Bob con sus llaves...")
    
    alice_keys = RSAKeyManager()
    alice_keys.generate_keys(2048)
    alice_encryption = RSAEncryption(alice_keys)
    alice_signature = DigitalSignature(alice_keys)
    
    bob_keys = RSAKeyManager()
    bob_keys.generate_keys(2048)
    bob_encryption = RSAEncryption(bob_keys)  
    bob_signature = DigitalSignature(bob_keys)
    
    # Mensaje de Alice para Bob
    mensaje_original = "Bob, el nuevo presupuesto es $250,000. Procede con la aprobación. - Alice"
    
    print(f"\n📝 Alice quiere enviar de forma segura:")
    print(f"   '{mensaje_original}'")
    
    # PASO 1: Alice firma el mensaje (autenticidad)
    print(f"\n✍️ PASO 1: Alice firma el mensaje con su llave privada...")
    mensaje_firmado = alice_signature.sign_message(mensaje_original)
    print(f"✅ Mensaje firmado para garantizar autenticidad")
    
    # PASO 2: Alice cifra el mensaje firmado (confidencialidad)
    print(f"\n🔐 PASO 2: Alice cifra el mensaje firmado con la llave pública de Bob...")
    # Convertir el documento firmado a JSON para cifrarlo
    import json
    documento_json = json.dumps(mensaje_firmado, ensure_ascii=False)
    mensaje_cifrado = alice_encryption.encrypt_message(documento_json, bob_keys.public_key)
    print(f"✅ Mensaje cifrado para garantizar confidencialidad")
    
    # TRANSMISIÓN (simular envío por internet)
    print(f"\n📡 TRANSMISIÓN: Enviando mensaje por canal inseguro...")
    print(f"🔐 Mensaje transmitido (cifrado): {mensaje_cifrado[:60]}...")
    time.sleep(1)  # Simular transmisión
    
    # PASO 3: Bob descifra el mensaje
    print(f"\n🔓 PASO 3: Bob descifra con su llave privada...")
    documento_descifrado_json = bob_encryption.decrypt_message(mensaje_cifrado)
    documento_descifrado = json.loads(documento_descifrado_json)
    print(f"✅ Mensaje descifrado exitosamente")
    
    # PASO 4: Bob verifica la firma
    print(f"\n🔍 PASO 4: Bob verifica la firma con la llave pública de Alice...")
    firma_valida = bob_signature.verify_signature(documento_descifrado, alice_keys.public_key)
    
    # Mostrar resultado final
    mensaje_final = documento_descifrado['message']
    
    print(f"\n📬 RESULTADO FINAL:")
    print(f"   📝 Mensaje recibido: '{mensaje_final}'")
    print(f"   ✍️  Firmado por: Alice")
    print(f"   ✅ Firma válida: {'Sí' if firma_valida else 'No'}")
    print(f"   🕐 Timestamp: {documento_descifrado['timestamp']}")
    
    # Verificar que todo funcionó
    if mensaje_original == mensaje_final and firma_valida:
        print(f"\n🎯 ¡COMUNICACIÓN COMPLETAMENTE SEGURA LOGRADA!")
        print(f"   🔒 CONFIDENCIALIDAD: Solo Bob pudo leer el mensaje")
        print(f"   ✅ AUTENTICIDAD: Bob sabe que Alice lo envió")
        print(f"   🛡️  INTEGRIDAD: Bob sabe que no fue modificado")
        print(f"   📋 NO REPUDIO: Alice no puede negar haberlo enviado")
    
    input("\n⏸️  Presiona Enter para continuar...")


def ejemplo_5_ventajas_desventajas():
    """
    Ejemplo 5: Análisis de ventajas y desventajas vs criptografía simétrica
    """
    print("\n" + "="*60)
    print("⚖️ EJEMPLO 5: RSA vs CRIPTOGRAFÍA SIMÉTRICA")
    print("="*60)
    
    print("""
🔄 CRIPTOGRAFÍA SIMÉTRICA (ej: AES):
    Una sola llave para cifrar y descifrar
    
🔑 CRIPTOGRAFÍA ASIMÉTRICA (ej: RSA):  
    Dos llaves relacionadas matemáticamente
    """)
    
    # Demostración de rendimiento
    print("🧪 COMPARACIÓN DE RENDIMIENTO:")
    print("-" * 35)
    
    # Configurar sistemas
    key_manager = RSAKeyManager()
    key_manager.generate_keys(2048)
    rsa_encryption = RSAEncryption(key_manager)
    
    mensaje_test = "Este es un mensaje de prueba para comparar rendimiento entre sistemas de cifrado simétrico y asimétrico." * 5
    
    print(f"📝 Mensaje de prueba: {len(mensaje_test)} caracteres")
    
    # Medir tiempo de RSA
    print(f"\n⏱️  Midiendo tiempo de cifrado RSA...")
    inicio_rsa = time.time()
    mensaje_cifrado_rsa = rsa_encryption.encrypt_message(mensaje_test)
    tiempo_cifrado_rsa = time.time() - inicio_rsa
    
    inicio_rsa_desc = time.time()
    mensaje_descifrado_rsa = rsa_encryption.decrypt_message(mensaje_cifrado_rsa)
    tiempo_descifrado_rsa = time.time() - inicio_rsa_desc
    
    print(f"   🔐 Cifrado RSA: {tiempo_cifrado_rsa:.3f} segundos")
    print(f"   🔓 Descifrado RSA: {tiempo_descifrado_rsa:.3f} segundos")
    print(f"   📏 Tamaño cifrado: {len(mensaje_cifrado_rsa)} caracteres")
    
    # Mostrar comparación teórica con AES
    print(f"\n📊 COMPARACIÓN TEÓRICA CON AES:")
    print(f"   🚀 AES cifrado: ~0.001 segundos (1000x más rápido)")
    print(f"   🚀 AES descifrado: ~0.001 segundos (1000x más rápido)")
    print(f"   💾 AES tamaño: ~{len(mensaje_test)} caracteres (sin expansión)")
    
    # Análisis completo
    print(f"\n" + "="*60)
    print(f"📈 ANÁLISIS COMPARATIVO COMPLETO")
    print(f"="*60)
    
    print(f"""
🔑 CRIPTOGRAFÍA ASIMÉTRICA (RSA):

✅ VENTAJAS:
   • No necesitas compartir claves secretas previamente
   • Soluciona el problema de distribución de llaves
   • Permite firmas digitales (no repudio)
   • Ideal para comunicación con desconocidos
   • Base de la infraestructura PKI (Internet seguro)

❌ DESVENTAJAS:
   • Mucho más lenta ({tiempo_cifrado_rsa:.0f}ms vs ~1ms)
   • Consume más recursos computacionales
   • Mensajes cifrados son más grandes
   • Limitada por el tamaño de la llave (chunks)
   • Vulnerable a ataques de computación cuántica

🔐 CRIPTOGRAFÍA SIMÉTRICA (AES):

✅ VENTAJAS:
   • Extremadamente rápida (~1000x más que RSA)
   • Eficiente en recursos
   • No hay límite práctico en tamaño de mensaje
   • Resistente a ataques cuánticos (con llaves grandes)
   • Ideal para grandes volúmenes de datos

❌ DESVENTAJAS:
   • Problema de distribución de llaves
   • Ambas partes deben conocer la llave secreta
   • No proporciona firmas digitales nativas
   • Difícil escalabilidad (n² llaves para n usuarios)
   • No soluciona autenticación por sí sola
    """)
    
    print(f"\n💡 SOLUCIÓN HÍBRIDA (usada en HTTPS/TLS):")
    print(f"""
🔄 MEJOR DE AMBOS MUNDOS:
   1. RSA para intercambiar llaves simétricas (handshake)
   2. AES para cifrar los datos reales (bulk encryption)
   3. RSA para firmas digitales (autenticación)
   
   Resultado: Seguridad de RSA + Velocidad de AES
    """)
    
    input("\n⏸️  Presiona Enter para finalizar los ejemplos...")


def mostrar_menu():
    """
    Muestra el menú de ejemplos disponibles
    """
    print("\n" + "="*60)
    print("📚 EJEMPLOS EDUCATIVOS - CRIPTOGRAFÍA RSA")
    print("="*60)
    
    ejemplos = [
        ("1", "Conceptos básicos de llaves RSA", ejemplo_1_conceptos_basicos),
        ("2", "Cifrado y descifrado básico", ejemplo_2_cifrado_basico),
        ("3", "Firmas digitales para autenticidad", ejemplo_3_firmas_digitales),
        ("4", "Comunicación segura completa", ejemplo_4_comunicacion_completa),
        ("5", "Ventajas y desventajas vs simétrica", ejemplo_5_ventajas_desventajas),
        ("6", "Ejecutar todos los ejemplos", ejecutar_todos),
        ("0", "Salir", None)
    ]
    
    print("\n📋 Selecciona un ejemplo para ejecutar:\n")
    
    for num, desc, _ in ejemplos:
        print(f"   {num}. {desc}")
    
    return ejemplos


def ejecutar_todos():
    """
    Ejecuta todos los ejemplos en secuencia
    """
    print("\n🚀 EJECUTANDO TODOS LOS EJEMPLOS EN SECUENCIA")
    print("=" * 50)
    
    ejemplos_funciones = [
        ejemplo_1_conceptos_basicos,
        ejemplo_2_cifrado_basico,
        ejemplo_3_firmas_digitales,
        ejemplo_4_comunicacion_completa,
        ejemplo_5_ventajas_desventajas
    ]
    
    for i, ejemplo_func in enumerate(ejemplos_funciones, 1):
        print(f"\n🔄 Ejecutando ejemplo {i}/{len(ejemplos_funciones)}...")
        ejemplo_func()
    
    print("\n🎯 ¡Todos los ejemplos completados!")
    print("🎓 Has aprendido todos los conceptos fundamentales de RSA")


def main():
    """
    Función principal del módulo de ejemplos
    """
    print("🎓 BIENVENIDO A LOS EJEMPLOS EDUCATIVOS DE CRIPTOGRAFÍA RSA")
    print("=" * 65)
    
    print("""
🎯 OBJETIVO:
   Aprender los conceptos fundamentales de criptografía de clave pública
   a través de ejemplos prácticos y demostraciones interactivas.
   
📚 QUÉ APRENDERÁS:
   • Conceptos básicos de llaves públicas y privadas
   • Cómo funciona el cifrado y descifrado RSA  
   • Qué son las firmas digitales y por qué son importantes
   • Cómo lograr comunicación completamente segura
   • Ventajas y limitaciones de RSA vs criptografía simétrica
    """)
    
    while True:
        ejemplos = mostrar_menu()
        
        try:
            eleccion = input("\n🔸 Ingresa tu elección (0-6): ").strip()
            
            # Buscar la función correspondiente
            ejemplo_seleccionado = None
            for num, _, func in ejemplos:
                if eleccion == num:
                    ejemplo_seleccionado = func
                    break
            
            if eleccion == "0":
                print("\n👋 ¡Gracias por aprender con nosotros!")
                print("🎓 Espero que hayas disfrutado explorando la criptografía RSA")
                break
            elif ejemplo_seleccionado:
                ejemplo_seleccionado()
            else:
                print("\n❌ Opción no válida. Por favor, selecciona un número del 0 al 6.")
                
        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta luego!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Por favor, intenta nuevamente.")


if __name__ == "__main__":
    main()