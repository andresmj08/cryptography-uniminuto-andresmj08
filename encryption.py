"""
Sistema de Cifrado y Descifrado RSA
===================================

Este módulo implementa las funciones de cifrado y descifrado usando RSA.
Incluye ejemplos prácticos de cómo usar criptografía de clave pública para
proteger mensajes y garantizar comunicación segura.

Conceptos clave:
- Cifrado con clave pública (solo el dueño de la clave privada puede descifrar)
- Descifrado con clave privada
- Gestión de mensajes largos (chunking)
- Padding seguro (OAEP)

Autor: Proyecto Académico - Criptografía de Clave Pública
"""

from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes
import base64
import textwrap
from key_manager import RSAKeyManager

class RSAEncryption:
    """
    Clase para manejar cifrado y descifrado de mensajes usando RSA
    """
    
    def __init__(self, key_manager=None):
        """
        Inicializa el sistema de cifrado
        
        Args:
            key_manager (RSAKeyManager): Instancia del gestor de llaves
        """
        self.key_manager = key_manager or RSAKeyManager()
    
    def encrypt_message(self, message, public_key=None):
        """
        Cifra un mensaje usando la clave pública
        
        Args:
            message (str): Mensaje a cifrar
            public_key: Clave pública a usar (si no se especifica, usa la del manager)
        
        Returns:
            str: Mensaje cifrado en base64
        """
        # Usar la clave pública especificada o la del manager
        pub_key = public_key or self.key_manager.public_key
        
        if not pub_key:
            raise ValueError("No hay clave pública disponible para cifrar")
        
        # Convertir mensaje a bytes
        message_bytes = message.encode('utf-8')
        
        # Calcular el tamaño máximo del chunk basado en el tamaño de la llave
        key_size = pub_key.key_size
        max_chunk_size = (key_size // 8) - 2 * (hashes.SHA256().digest_size) - 2
        
        print(f"🔒 Cifrando mensaje con clave RSA de {key_size} bits...")
        print(f"📏 Tamaño máximo por chunk: {max_chunk_size} bytes")
        
        # Dividir el mensaje en chunks si es necesario
        chunks = []
        for i in range(0, len(message_bytes), max_chunk_size):
            chunk = message_bytes[i:i + max_chunk_size]
            chunks.append(chunk)
        
        print(f"📦 Mensaje dividido en {len(chunks)} chunk(s)")
        
        # Cifrar cada chunk
        encrypted_chunks = []
        for i, chunk in enumerate(chunks):
            print(f"🔐 Cifrando chunk {i+1}/{len(chunks)} ({len(chunk)} bytes)...")
            
            encrypted_chunk = pub_key.encrypt(
                chunk,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            encrypted_chunks.append(encrypted_chunk)
        
        # Combinar todos los chunks cifrados
        encrypted_data = b''.join(encrypted_chunks)
        
        # Convertir a base64 para facilitar el almacenamiento/transmisión
        encrypted_b64 = base64.b64encode(encrypted_data).decode('utf-8')
        
        print(f"✅ Mensaje cifrado exitosamente")
        print(f"📏 Tamaño original: {len(message_bytes)} bytes")
        print(f"📏 Tamaño cifrado: {len(encrypted_data)} bytes")
        
        return encrypted_b64
    
    def decrypt_message(self, encrypted_message_b64, private_key=None):
        """
        Descifra un mensaje usando la clave privada
        
        Args:
            encrypted_message_b64 (str): Mensaje cifrado en base64
            private_key: Clave privada a usar (si no se especifica, usa la del manager)
        
        Returns:
            str: Mensaje descifrado
        """
        # Usar la clave privada especificada o la del manager
        priv_key = private_key or self.key_manager.private_key
        
        if not priv_key:
            raise ValueError("No hay clave privada disponible para descifrar")
        
        print("🔓 Descifrando mensaje...")
        
        # Decodificar desde base64
        encrypted_data = base64.b64decode(encrypted_message_b64.encode('utf-8'))
        
        # Calcular el tamaño de cada chunk cifrado
        key_size = priv_key.key_size
        chunk_size = key_size // 8  # Cada chunk cifrado tiene el tamaño de la llave
        
        # Dividir en chunks
        encrypted_chunks = []
        for i in range(0, len(encrypted_data), chunk_size):
            chunk = encrypted_data[i:i + chunk_size]
            encrypted_chunks.append(chunk)
        
        print(f"📦 Mensaje dividido en {len(encrypted_chunks)} chunk(s) cifrados")
        
        # Descifrar cada chunk
        decrypted_chunks = []
        for i, encrypted_chunk in enumerate(encrypted_chunks):
            print(f"🔓 Descifrando chunk {i+1}/{len(encrypted_chunks)}...")
            
            decrypted_chunk = priv_key.decrypt(
                encrypted_chunk,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            decrypted_chunks.append(decrypted_chunk)
        
        # Combinar todos los chunks descifrados
        decrypted_data = b''.join(decrypted_chunks)
        
        # Convertir de bytes a string
        decrypted_message = decrypted_data.decode('utf-8')
        
        print("✅ Mensaje descifrado exitosamente")
        
        return decrypted_message
    
    def demonstrate_encryption(self, message="¡Hola! Este es un mensaje secreto usando RSA."):
        """
        Demuestra el proceso completo de cifrado y descifrado
        
        Args:
            message (str): Mensaje a usar en la demostración
        """
        print("\n" + "="*60)
        print("🧪 DEMOSTRACIÓN DE CIFRADO Y DESCIFRADO RSA")
        print("="*60)
        
        # Verificar que tenemos llaves
        if not self.key_manager.public_key or not self.key_manager.private_key:
            print("⚠️  Generando llaves para la demostración...")
            self.key_manager.generate_keys(2048)
        
        print(f"\n📝 Mensaje original:")
        print(f"   '{message}'")
        print(f"📏 Longitud: {len(message)} caracteres")
        
        # Cifrar el mensaje
        print("\n" + "-"*40)
        encrypted_message = self.encrypt_message(message)
        
        print(f"\n🔐 Mensaje cifrado (Base64):")
        # Mostrar el mensaje cifrado de forma legible
        wrapped_encrypted = textwrap.fill(encrypted_message, width=60)
        for line in wrapped_encrypted.split('\n'):
            print(f"   {line}")
        
        # Descifrar el mensaje
        print("\n" + "-"*40)
        decrypted_message = self.decrypt_message(encrypted_message)
        
        print(f"\n📝 Mensaje descifrado:")
        print(f"   '{decrypted_message}'")
        
        # Verificar que son iguales
        if message == decrypted_message:
            print("\n✅ ¡Éxito! El mensaje fue cifrado y descifrado correctamente")
        else:
            print("\n❌ Error: El mensaje descifrado no coincide con el original")
        
        return encrypted_message, decrypted_message


class SecureCommunication:
    """
    Clase para simular comunicación segura entre dos partes
    usando criptografía de clave pública
    """
    
    def __init__(self):
        self.participants = {}
    
    def add_participant(self, name):
        """
        Añade un participante con sus llaves
        
        Args:
            name (str): Nombre del participante
        
        Returns:
            dict: Información del participante
        """
        key_manager = RSAKeyManager()
        key_manager.generate_keys(2048)
        
        encryption_system = RSAEncryption(key_manager)
        
        self.participants[name] = {
            'key_manager': key_manager,
            'encryption': encryption_system,
            'messages_sent': [],
            'messages_received': []
        }
        
        print(f"👤 Participante '{name}' añadido con llaves RSA")
        return self.participants[name]
    
    def send_secure_message(self, sender, recipient, message):
        """
        Envía un mensaje cifrado de un participante a otro
        
        Args:
            sender (str): Nombre del remitente
            recipient (str): Nombre del destinatario
            message (str): Mensaje a enviar
        
        Returns:
            str: Mensaje cifrado
        """
        if sender not in self.participants:
            raise ValueError(f"Participante '{sender}' no encontrado")
        if recipient not in self.participants:
            raise ValueError(f"Participante '{recipient}' no encontrado")
        
        print(f"\n📧 {sender} → {recipient}")
        print(f"💬 Mensaje: '{message}'")
        
        # Obtener la clave pública del destinatario
        recipient_public_key = self.participants[recipient]['key_manager'].public_key
        
        # El remitente cifra con la clave pública del destinatario
        sender_encryption = self.participants[sender]['encryption']
        encrypted_message = sender_encryption.encrypt_message(message, recipient_public_key)
        
        # Registrar el mensaje
        self.participants[sender]['messages_sent'].append({
            'to': recipient,
            'message': message,
            'encrypted': encrypted_message
        })
        
        self.participants[recipient]['messages_received'].append({
            'from': sender,
            'encrypted': encrypted_message,
            'decrypted': None  # Se descifrará cuando se lea
        })
        
        return encrypted_message
    
    def read_secure_message(self, recipient, sender):
        """
        Lee y descifra un mensaje recibido
        
        Args:
            recipient (str): Nombre del destinatario
            sender (str): Nombre del remitente
        
        Returns:
            str: Mensaje descifrado
        """
        if recipient not in self.participants:
            raise ValueError(f"Participante '{recipient}' no encontrado")
        
        # Buscar el mensaje del remitente especificado
        recipient_data = self.participants[recipient]
        
        for msg in recipient_data['messages_received']:
            if msg['from'] == sender and msg['decrypted'] is None:
                print(f"\n📬 {recipient} leyendo mensaje de {sender}")
                
                # Descifrar con la clave privada del destinatario
                recipient_encryption = recipient_data['encryption']
                decrypted_message = recipient_encryption.decrypt_message(msg['encrypted'])
                
                # Guardar el mensaje descifrado
                msg['decrypted'] = decrypted_message
                
                print(f"💬 Mensaje descifrado: '{decrypted_message}'")
                return decrypted_message
        
        print(f"📪 No hay mensajes nuevos de {sender} para {recipient}")
        return None
    
    def demonstrate_secure_communication(self):
        """
        Demuestra comunicación segura entre Alice y Bob
        """
        print("\n" + "="*60)
        print("👥 DEMOSTRACIÓN DE COMUNICACIÓN SEGURA")
        print("="*60)
        
        # Crear participantes
        print("\n🏗️  Configurando participantes...")
        self.add_participant("Alice")
        self.add_participant("Bob")
        
        # Alice envía un mensaje a Bob
        print("\n📤 Alice envía mensaje secreto a Bob:")
        encrypted_msg1 = self.send_secure_message(
            "Alice", "Bob", 
            "Hola Bob, encontrémonos en el café a las 3 PM. Es confidencial."
        )
        
        # Bob lee el mensaje de Alice
        print("\n📥 Bob lee el mensaje de Alice:")
        self.read_secure_message("Bob", "Alice")
        
        # Bob responde a Alice
        print("\n📤 Bob responde a Alice:")
        encrypted_msg2 = self.send_secure_message(
            "Bob", "Alice",
            "Perfecto Alice, allí estaré. Gracias por usar cifrado RSA."
        )
        
        # Alice lee la respuesta de Bob
        print("\n📥 Alice lee la respuesta de Bob:")
        self.read_secure_message("Alice", "Bob")
        
        print("\n✅ Comunicación segura completada exitosamente!")
        print("🔒 Todos los mensajes fueron cifrados con las claves públicas de los destinatarios")
        print("🔑 Solo los destinatarios pueden descifrar con sus claves privadas")


def main():
    """
    Función principal para demostrar el sistema de cifrado
    """
    print("🚀 SISTEMA DE CIFRADO RSA - DEMOSTRACIÓN")
    print("="*50)
    
    # Crear gestor de llaves
    key_manager = RSAKeyManager()
    key_manager.generate_keys(2048)
    
    # Crear sistema de cifrado
    encryption = RSAEncryption(key_manager)
    
    # Demostrar cifrado básico
    encryption.demonstrate_encryption(
        "Este es un mensaje secreto para demostrar cómo funciona RSA. "
        "La criptografía de clave pública permite comunicación segura sin "
        "necesidad de compartir claves secretas previamente. ¡Increíble!"
    )
    
    # Demostrar comunicación segura
    comm = SecureCommunication()
    comm.demonstrate_secure_communication()
    
    print("\n🎯 Demostración completada. ¡Has visto RSA en acción!")


if __name__ == "__main__":
    main()