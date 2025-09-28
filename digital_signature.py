"""
Sistema de Firmas Digitales RSA
===============================

Este módulo implementa firmas digitales usando RSA para garantizar:
- Autenticidad: Verificar quién envió el mensaje
- Integridad: Verificar que el mensaje no fue modificado
- No repudio: El emisor no puede negar haber enviado el mensaje

Conceptos clave:
- Firma con clave privada (solo el dueño puede firmar)
- Verificación con clave pública (cualquiera puede verificar)
- Hash del mensaje para firmar documentos largos
- Timestamping para auditorías

Autor: Proyecto Académico - Criptografía de Clave Pública
"""

from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes
import base64
import hashlib
import datetime
import json
from key_manager import RSAKeyManager

class DigitalSignature:
    """
    Clase para manejar firmas digitales RSA
    """
    
    def __init__(self, key_manager=None):
        """
        Inicializa el sistema de firmas digitales
        
        Args:
            key_manager (RSAKeyManager): Instancia del gestor de llaves
        """
        self.key_manager = key_manager or RSAKeyManager()
    
    def sign_message(self, message, private_key=None, include_timestamp=True):
        """
        Firma un mensaje usando la clave privada
        
        Args:
            message (str): Mensaje a firmar
            private_key: Clave privada a usar (si no se especifica, usa la del manager)
            include_timestamp (bool): Si incluir timestamp en la firma
        
        Returns:
            dict: Información de la firma incluyendo el mensaje, firma y metadatos
        """
        # Usar la clave privada especificada o la del manager
        priv_key = private_key or self.key_manager.private_key
        
        if not priv_key:
            raise ValueError("No hay clave privada disponible para firmar")
        
        print("✍️  Firmando mensaje digitalmente...")
        
        # Crear timestamp si es solicitado
        timestamp = datetime.datetime.now().isoformat() if include_timestamp else None
        
        # Crear el contenido a firmar (mensaje + timestamp si existe)
        content_to_sign = message
        if timestamp:
            content_to_sign += f"|timestamp:{timestamp}"
        
        # Convertir a bytes
        message_bytes = content_to_sign.encode('utf-8')
        
        # Crear hash del mensaje (para documentos largos)
        message_hash = hashlib.sha256(message_bytes).digest()
        
        print(f"📄 Mensaje: '{message}'")
        if timestamp:
            print(f"🕐 Timestamp: {timestamp}")
        print(f"🔢 Hash SHA256: {message_hash.hex()[:32]}...")
        
        # Firmar el hash del mensaje
        signature = priv_key.sign(
            message_hash,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        
        # Convertir firma a base64
        signature_b64 = base64.b64encode(signature).decode('utf-8')
        
        # Crear objeto de firma completo
        signed_document = {
            'message': message,
            'signature': signature_b64,
            'timestamp': timestamp,
            'algorithm': 'RSA-PSS with SHA256',
            'key_size': priv_key.key_size,
            'content_hash': message_hash.hex()
        }
        
        print(f"✅ Mensaje firmado exitosamente")
        print(f"🔑 Tamaño de llave: {priv_key.key_size} bits")
        print(f"📏 Tamaño de firma: {len(signature)} bytes")
        
        return signed_document
    
    def verify_signature(self, signed_document, public_key=None, verbose=True):
        """
        Verifica la firma de un mensaje usando la clave pública
        
        Args:
            signed_document (dict): Documento firmado devuelto por sign_message
            public_key: Clave pública a usar (si no se especifica, usa la del manager)
            verbose (bool): Si mostrar información detallada
        
        Returns:
            bool: True si la firma es válida, False en caso contrario
        """
        # Usar la clave pública especificada o la del manager
        pub_key = public_key or self.key_manager.public_key
        
        if not pub_key:
            raise ValueError("No hay clave pública disponible para verificar")
        
        if verbose:
            print("🔍 Verificando firma digital...")
        
        try:
            # Extraer información del documento
            message = signed_document['message']
            signature_b64 = signed_document['signature']
            timestamp = signed_document.get('timestamp')
            
            # Recrear el contenido que fue firmado
            content_to_verify = message
            if timestamp:
                content_to_verify += f"|timestamp:{timestamp}"
            
            # Convertir a bytes y crear hash
            message_bytes = content_to_verify.encode('utf-8')
            message_hash = hashlib.sha256(message_bytes).digest()
            
            # Decodificar la firma
            signature = base64.b64decode(signature_b64.encode('utf-8'))
            
            if verbose:
                print(f"📄 Verificando mensaje: '{message}'")
                if timestamp:
                    print(f"🕐 Timestamp: {timestamp}")
                print(f"🔢 Hash calculado: {message_hash.hex()[:32]}...")
                print(f"🔢 Hash esperado:  {signed_document.get('content_hash', 'N/A')[:32]}...")
            
            # Verificar que los hashes coinciden
            expected_hash = signed_document.get('content_hash', '')
            if message_hash.hex() != expected_hash:
                if verbose:
                    print("❌ Los hashes no coinciden - el mensaje fue modificado")
                return False
            
            # Verificar la firma
            pub_key.verify(
                signature,
                message_hash,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            
            if verbose:
                print("✅ Firma válida - El mensaje es auténtico e íntegro")
            
            return True
            
        except Exception as e:
            if verbose:
                print(f"❌ Firma inválida: {str(e)}")
            return False
    
    def demonstrate_digital_signature(self, message="Este documento debe ser firmado para garantizar su autenticidad."):
        """
        Demuestra el proceso completo de firma y verificación
        
        Args:
            message (str): Mensaje a usar en la demostración
        """
        print("\n" + "="*60)
        print("📝 DEMOSTRACIÓN DE FIRMAS DIGITALES RSA")
        print("="*60)
        
        # Verificar que tenemos llaves
        if not self.key_manager.public_key or not self.key_manager.private_key:
            print("⚠️  Generando llaves para la demostración...")
            self.key_manager.generate_keys(2048)
        
        # Firmar el mensaje
        print("\n" + "-"*40)
        print("PASO 1: FIRMAR EL MENSAJE")
        print("-"*40)
        
        signed_doc = self.sign_message(message)
        
        # Mostrar información de la firma
        print(f"\n📋 Información de la firma:")
        print(f"   Algoritmo: {signed_doc['algorithm']}")
        print(f"   Tamaño de llave: {signed_doc['key_size']} bits")
        print(f"   Timestamp: {signed_doc['timestamp']}")
        
        # Verificar la firma (caso válido)
        print("\n" + "-"*40)
        print("PASO 2: VERIFICAR FIRMA VÁLIDA")
        print("-"*40)
        
        is_valid = self.verify_signature(signed_doc)
        
        # Demostrar qué pasa si el mensaje es modificado
        print("\n" + "-"*40)
        print("PASO 3: VERIFICAR MENSAJE MODIFICADO")
        print("-"*40)
        
        # Crear una copia del documento pero con mensaje modificado
        tampered_doc = signed_doc.copy()
        tampered_doc['message'] = message + " [MENSAJE MODIFICADO]"
        
        print("🔧 Simulando modificación del mensaje...")
        is_tampered_valid = self.verify_signature(tampered_doc)
        
        # Resumen
        print("\n" + "="*60)
        print("📊 RESUMEN DE LA DEMOSTRACIÓN")
        print("="*60)
        print(f"✅ Firma de mensaje original: {'VÁLIDA' if is_valid else 'INVÁLIDA'}")
        print(f"❌ Firma de mensaje modificado: {'VÁLIDA' if is_tampered_valid else 'INVÁLIDA'}")
        print("\n🎯 Esto demuestra que las firmas digitales detectan modificaciones!")
        
        return signed_doc


class DocumentSigner:
    """
    Clase para firmar diferentes tipos de documentos
    """
    
    def __init__(self, signer_name, key_manager=None):
        """
        Inicializa el firmador de documentos
        
        Args:
            signer_name (str): Nombre del firmante
            key_manager (RSAKeyManager): Gestor de llaves
        """
        self.signer_name = signer_name
        self.key_manager = key_manager or RSAKeyManager()
        self.signature_system = DigitalSignature(self.key_manager)
        self.signed_documents = []
    
    def sign_document(self, document_type, content, metadata=None):
        """
        Firma un documento con metadatos adicionales
        
        Args:
            document_type (str): Tipo de documento (contrato, email, etc.)
            content (str): Contenido del documento
            metadata (dict): Metadatos adicionales
        
        Returns:
            dict: Documento firmado con metadatos
        """
        print(f"📝 {self.signer_name} firmando {document_type}...")
        
        # Crear metadatos completos
        full_metadata = {
            'document_type': document_type,
            'signer': self.signer_name,
            'metadata': metadata or {}
        }
        
        # Firmar el contenido
        signed_doc = self.signature_system.sign_message(content)
        
        # Agregar metadatos
        signed_doc.update(full_metadata)
        
        # Guardar en historial
        self.signed_documents.append(signed_doc)
        
        print(f"✅ {document_type} firmado por {self.signer_name}")
        
        return signed_doc
    
    def verify_document(self, signed_document, verifier_public_key):
        """
        Verifica un documento firmado por otro usuario
        
        Args:
            signed_document (dict): Documento firmado
            verifier_public_key: Clave pública del firmante original
        
        Returns:
            bool: True si es válido
        """
        signer = signed_document.get('signer', 'Desconocido')
        doc_type = signed_document.get('document_type', 'Documento')
        
        print(f"🔍 Verificando {doc_type} firmado por {signer}...")
        
        return self.signature_system.verify_signature(
            signed_document, 
            verifier_public_key
        )
    
    def get_signing_history(self):
        """
        Obtiene el historial de documentos firmados
        
        Returns:
            list: Lista de documentos firmados
        """
        return self.signed_documents
    
    def demonstrate_document_workflow(self):
        """
        Demuestra un flujo completo de firma de documentos
        """
        print("\n" + "="*60)
        print(f"📋 FLUJO DE FIRMA DE DOCUMENTOS - {self.signer_name}")
        print("="*60)
        
        # Generar llaves si no existen
        if not self.key_manager.public_key or not self.key_manager.private_key:
            print("🔑 Generando llaves para el firmante...")
            self.key_manager.generate_keys(2048)
        
        # Firmar diferentes tipos de documentos
        documents = [
            {
                'type': 'Contrato',
                'content': 'Acuerdo de prestación de servicios de consultoría por $5000 USD.',
                'metadata': {'valor': 5000, 'moneda': 'USD', 'vigencia': '1 año'}
            },
            {
                'type': 'Email',
                'content': 'Estimado cliente, adjunto encuentra la propuesta solicitada.',
                'metadata': {'destinatario': 'cliente@empresa.com', 'urgencia': 'normal'}
            },
            {
                'type': 'Certificado',
                'content': 'Se certifica que el portador completó el curso de Criptografía.',
                'metadata': {'curso': 'Criptografía RSA', 'calificacion': 95}
            }
        ]
        
        signed_docs = []
        for doc in documents:
            print(f"\n📄 Firmando {doc['type']}...")
            signed_doc = self.sign_document(
                doc['type'], 
                doc['content'], 
                doc['metadata']
            )
            signed_docs.append(signed_doc)
        
        # Mostrar resumen
        print(f"\n📊 RESUMEN DE {self.signer_name}")
        print("-" * 30)
        print(f"📝 Documentos firmados: {len(self.signed_documents)}")
        
        for i, doc in enumerate(self.signed_documents, 1):
            print(f"   {i}. {doc['document_type']} - {doc['timestamp'][:19]}")
        
        return signed_docs


def main():
    """
    Función principal para demostrar el sistema de firmas digitales
    """
    print("🚀 SISTEMA DE FIRMAS DIGITALES RSA - DEMOSTRACIÓN")
    print("="*55)
    
    # Crear gestor de llaves
    key_manager = RSAKeyManager()
    key_manager.generate_keys(2048)
    
    # Demostración básica de firmas
    signature_system = DigitalSignature(key_manager)
    signature_system.demonstrate_digital_signature(
        "Este es un documento importante que requiere verificación de autenticidad e integridad."
    )
    
    # Demostración de flujo de documentos
    print("\n" + "="*60)
    print("👤 DEMOSTRACIÓN DE FIRMANTE DE DOCUMENTOS")
    print("="*60)
    
    # Crear firmantes
    alice_keys = RSAKeyManager()
    alice_keys.generate_keys(2048)
    alice = DocumentSigner("Alice (Abogada)", alice_keys)
    
    bob_keys = RSAKeyManager()  
    bob_keys.generate_keys(2048)
    bob = DocumentSigner("Bob (Contador)", bob_keys)
    
    # Alice firma documentos
    alice_docs = alice.demonstrate_document_workflow()
    
    # Bob verifica un documento de Alice
    print(f"\n🔍 Bob verificando documento de Alice...")
    first_doc = alice_docs[0]
    is_valid = bob.verify_document(first_doc, alice_keys.public_key)
    
    print(f"\n🎯 Resultado: El documento de Alice es {'VÁLIDO' if is_valid else 'INVÁLIDO'}")
    
    print("\n✅ Demostración de firmas digitales completada!")
    print("🔒 Las firmas digitales garantizan autenticidad, integridad y no repudio")


if __name__ == "__main__":
    main()