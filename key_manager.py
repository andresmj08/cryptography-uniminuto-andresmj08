"""
Gestor de Llaves Criptográficas - RSA
=====================================

Este módulo implementa un sistema completo de gestión de llaves RSA para 
criptografía de clave pública. Incluye:
- Generación de pares de llaves (pública/privada)
- Guardado y carga de llaves desde archivos
- Funciones de utilidad para manejo de llaves

Autor: Proyecto Académico - Criptografía de Clave Pública
"""

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
import os

class RSAKeyManager:
    """
    Clase para manejar la generación, guardado y carga de llaves RSA
    """
    
    def __init__(self):
        self.private_key = None
        self.public_key = None
    
    def generate_keys(self, key_size=2048):
        """
        Genera un par de llaves RSA (pública y privada)
        
        Args:
            key_size (int): Tamaño de la llave en bits (1024, 2048, 4096)
                          Más bits = más seguridad pero más lentitud
        
        Returns:
            tuple: (clave_privada, clave_publica)
        """
        print(f"🔑 Generando par de llaves RSA de {key_size} bits...")
        
        # Generar clave privada
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,  # Exponente público estándar
            key_size=key_size
        )
        
        # Obtener clave pública de la privada
        self.public_key = self.private_key.public_key()
        
        print("✅ Llaves generadas exitosamente!")
        return self.private_key, self.public_key
    
    def save_private_key(self, filename, password=None):
        """
        Guarda la clave privada en un archivo
        
        Args:
            filename (str): Nombre del archivo donde guardar
            password (bytes, optional): Contraseña para proteger la llave
        """
        if not self.private_key:
            raise ValueError("No hay clave privada para guardar. Genera las llaves primero.")
        
        # Configurar encriptación si se proporciona contraseña
        encryption_algorithm = serialization.NoEncryption()
        if password:
            encryption_algorithm = serialization.BestAvailableEncryption(password.encode())
        
        # Serializar y guardar
        private_pem = self.private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=encryption_algorithm
        )
        
        with open(filename, 'wb') as f:
            f.write(private_pem)
        
        print(f"🔐 Clave privada guardada en: {filename}")
    
    def save_public_key(self, filename):
        """
        Guarda la clave pública en un archivo
        
        Args:
            filename (str): Nombre del archivo donde guardar
        """
        if not self.public_key:
            raise ValueError("No hay clave pública para guardar. Genera las llaves primero.")
        
        public_pem = self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        with open(filename, 'wb') as f:
            f.write(public_pem)
        
        print(f"🔑 Clave pública guardada en: {filename}")
    
    def load_private_key(self, filename, password=None):
        """
        Carga una clave privada desde un archivo
        
        Args:
            filename (str): Nombre del archivo a cargar
            password (str, optional): Contraseña si la llave está protegida
        
        Returns:
            RSAPrivateKey: La clave privada cargada
        """
        if not os.path.exists(filename):
            raise FileNotFoundError(f"El archivo {filename} no existe.")
        
        with open(filename, 'rb') as f:
            private_pem = f.read()
        
        password_bytes = password.encode() if password else None
        
        self.private_key = serialization.load_pem_private_key(
            private_pem,
            password=password_bytes
        )
        
        # También obtener la clave pública
        self.public_key = self.private_key.public_key()
        
        print(f"🔓 Clave privada cargada desde: {filename}")
        return self.private_key
    
    def load_public_key(self, filename):
        """
        Carga una clave pública desde un archivo
        
        Args:
            filename (str): Nombre del archivo a cargar
        
        Returns:
            RSAPublicKey: La clave pública cargada
        """
        if not os.path.exists(filename):
            raise FileNotFoundError(f"El archivo {filename} no existe.")
        
        with open(filename, 'rb') as f:
            public_pem = f.read()
        
        self.public_key = serialization.load_pem_public_key(public_pem)
        
        print(f"🔑 Clave pública cargada desde: {filename}")
        return self.public_key
    
    def get_key_info(self):
        """
        Obtiene información sobre las llaves actuales
        
        Returns:
            dict: Información de las llaves
        """
        info = {}
        
        if self.private_key:
            key_size = self.private_key.key_size
            info['private_key'] = {
                'present': True,
                'key_size': key_size,
                'security_level': self._get_security_level(key_size)
            }
        else:
            info['private_key'] = {'present': False}
        
        if self.public_key:
            key_size = self.public_key.key_size
            info['public_key'] = {
                'present': True,
                'key_size': key_size,
                'security_level': self._get_security_level(key_size)
            }
        else:
            info['public_key'] = {'present': False}
        
        return info
    
    def _get_security_level(self, key_size):
        """
        Determina el nivel de seguridad basado en el tamaño de la llave
        """
        if key_size >= 4096:
            return "Muy Alta"
        elif key_size >= 2048:
            return "Alta"
        elif key_size >= 1024:
            return "Media (Obsoleta)"
        else:
            return "Baja (Insegura)"
    
    def display_key_info(self):
        """
        Muestra información detallada de las llaves en consola
        """
        info = self.get_key_info()
        
        print("\n" + "="*50)
        print("📋 INFORMACIÓN DE LLAVES RSA")
        print("="*50)
        
        # Información de clave privada
        if info['private_key']['present']:
            priv_info = info['private_key']
            print(f"🔐 Clave Privada: ✅ Presente")
            print(f"   Tamaño: {priv_info['key_size']} bits")
            print(f"   Seguridad: {priv_info['security_level']}")
        else:
            print(f"🔐 Clave Privada: ❌ No presente")
        
        # Información de clave pública
        if info['public_key']['present']:
            pub_info = info['public_key']
            print(f"🔑 Clave Pública: ✅ Presente")
            print(f"   Tamaño: {pub_info['key_size']} bits")
            print(f"   Seguridad: {pub_info['security_level']}")
        else:
            print(f"🔑 Clave Pública: ❌ No presente")
        
        print("="*50)


def main():
    """
    Función principal para demostrar el uso del KeyManager
    """
    print("🚀 Demostración del Gestor de Llaves RSA")
    print("-" * 40)
    
    # Crear instancia del gestor
    key_manager = RSAKeyManager()
    
    # Generar llaves
    key_manager.generate_keys(2048)
    
    # Mostrar información
    key_manager.display_key_info()
    
    # Guardar llaves
    os.makedirs("keys", exist_ok=True)
    key_manager.save_private_key("keys/private_key.pem", "mi_password_segura")
    key_manager.save_public_key("keys/public_key.pem")
    
    print("\n🎯 Demostración completada. Llaves guardadas en la carpeta 'keys/'")


if __name__ == "__main__":
    main()