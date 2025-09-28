"""
Caso Práctico: Sistema de Mensajería Segura Empresarial
=======================================================

Este ejemplo simula un caso real de uso de criptografía de clave pública
en un entorno empresarial donde empleados necesitan intercambiar información
confidencial de forma segura.

Escenario:
- Alice (CEO) necesita enviar información confidencial
- Bob (CFO) debe recibir y verificar la autenticidad
- Carol (Auditor) necesita verificar las comunicaciones
- Implementa cifrado, firmas digitales y cadena de confianza

Autor: Proyecto Académico - Criptografía de Clave Pública
"""

import json
import os
from datetime import datetime
from key_manager import RSAKeyManager
from encryption import RSAEncryption
from digital_signature import DigitalSignature, DocumentSigner

class SecureMessagingSystem:
    """
    Sistema completo de mensajería segura empresarial
    """
    
    def __init__(self, company_name="TechCorp"):
        self.company_name = company_name
        self.users = {}
        self.message_log = []
        self.company_ca = None  # Certificate Authority
        
        print(f"🏢 Inicializando Sistema de Mensajería Segura para {company_name}")
    
    def setup_company_ca(self):
        """
        Establece una Autoridad Certificadora (CA) de la empresa
        """
        print("\n🏛️ Configurando Autoridad Certificadora de la empresa...")
        
        ca_keys = RSAKeyManager()
        ca_keys.generate_keys(4096)  # Llaves más grandes para CA
        
        self.company_ca = {
            'name': f'{self.company_name} Certificate Authority',
            'keys': ca_keys,
            'signer': DocumentSigner(f'{self.company_name}-CA', ca_keys),
            'created': datetime.now().isoformat()
        }
        
        print(f"✅ CA establecida: {self.company_ca['name']}")
        print(f"🔑 Llave CA: {ca_keys.public_key.key_size} bits")
    
    def register_user(self, name, role, department):
        """
        Registra un nuevo usuario en el sistema
        
        Args:
            name (str): Nombre del usuario
            role (str): Cargo/rol del usuario
            department (str): Departamento
        
        Returns:
            dict: Información del usuario registrado
        """
        print(f"\n👤 Registrando usuario: {name}")
        
        # Generar llaves para el usuario
        user_keys = RSAKeyManager()
        user_keys.generate_keys(2048)
        
        # Crear sistemas de cifrado y firma
        encryption_system = RSAEncryption(user_keys)
        signature_system = DigitalSignature(user_keys)
        document_signer = DocumentSigner(name, user_keys)
        
        # Crear certificado del usuario (firmado por CA)
        if self.company_ca:
            certificate_content = f"Usuario: {name}, Rol: {role}, Departamento: {department}"
            user_certificate = self.company_ca['signer'].sign_document(
                'Certificado de Usuario',
                certificate_content,
                {
                    'user': name,
                    'role': role, 
                    'department': department,
                    'key_fingerprint': self._get_key_fingerprint(user_keys.public_key)
                }
            )
        else:
            user_certificate = None
        
        # Registrar usuario
        user_info = {
            'name': name,
            'role': role,
            'department': department,
            'keys': user_keys,
            'encryption': encryption_system,
            'signature': signature_system,
            'document_signer': document_signer,
            'certificate': user_certificate,
            'registered': datetime.now().isoformat(),
            'messages_sent': [],
            'messages_received': []
        }
        
        self.users[name] = user_info
        
        print(f"✅ Usuario {name} registrado como {role} en {department}")
        if user_certificate:
            print(f"📜 Certificado emitido por CA")
        
        return user_info
    
    def send_secure_message(self, sender_name, recipient_name, message, message_type="general", confidential=True):
        """
        Envía un mensaje seguro entre usuarios
        
        Args:
            sender_name (str): Nombre del remitente
            recipient_name (str): Nombre del destinatario
            message (str): Contenido del mensaje
            message_type (str): Tipo de mensaje
            confidential (bool): Si debe cifrarse
        
        Returns:
            dict: Mensaje enviado con toda la información de seguridad
        """
        if sender_name not in self.users:
            raise ValueError(f"Usuario remitente '{sender_name}' no encontrado")
        if recipient_name not in self.users:
            raise ValueError(f"Usuario destinatario '{recipient_name}' no encontrado")
        
        sender = self.users[sender_name]
        recipient = self.users[recipient_name]
        
        print(f"\n📧 {sender_name} ({sender['role']}) → {recipient_name} ({recipient['role']})")
        print(f"📋 Tipo: {message_type}")
        print(f"🔒 Confidencial: {'Sí' if confidential else 'No'}")
        
        # Crear el mensaje base
        message_data = {
            'id': len(self.message_log) + 1,
            'sender': sender_name,
            'recipient': recipient_name,
            'message': message,
            'message_type': message_type,
            'timestamp': datetime.now().isoformat(),
            'confidential': confidential
        }
        
        # Firmar el mensaje (para autenticidad)
        print("✍️  Firmando mensaje para autenticidad...")
        signature_data = sender['signature'].sign_message(message)
        message_data['signature'] = signature_data
        
        # Cifrar si es confidencial
        if confidential:
            print("🔐 Cifrando mensaje para confidencialidad...")
            # Cifrar con la clave pública del destinatario
            encrypted_message = sender['encryption'].encrypt_message(
                message, 
                recipient['keys'].public_key
            )
            message_data['encrypted_message'] = encrypted_message
            # Mantener el mensaje original solo para logging interno
            message_data['original_message'] = message
            message_data['message'] = "[MENSAJE CIFRADO]"
        
        # Registrar el mensaje
        self.message_log.append(message_data)
        sender['messages_sent'].append(message_data)
        recipient['messages_received'].append(message_data)
        
        print(f"📤 Mensaje enviado (ID: {message_data['id']})")
        
        return message_data
    
    def read_secure_message(self, recipient_name, message_id):
        """
        Lee un mensaje seguro recibido
        
        Args:
            recipient_name (str): Nombre del destinatario
            message_id (int): ID del mensaje
        
        Returns:
            dict: Mensaje descifrado y verificado
        """
        if recipient_name not in self.users:
            raise ValueError(f"Usuario '{recipient_name}' no encontrado")
        
        recipient = self.users[recipient_name]
        
        # Buscar el mensaje
        message_data = None
        for msg in recipient['messages_received']:
            if msg['id'] == message_id:
                message_data = msg
                break
        
        if not message_data:
            raise ValueError(f"Mensaje con ID {message_id} no encontrado")
        
        sender_name = message_data['sender']
        sender = self.users[sender_name]
        
        print(f"\n📬 {recipient_name} leyendo mensaje de {sender_name}")
        print(f"📋 ID: {message_id}, Tipo: {message_data['message_type']}")
        print(f"🕐 Enviado: {message_data['timestamp'][:19]}")
        
        # Descifrar si es necesario
        decrypted_message = message_data['message']
        if message_data['confidential'] and 'encrypted_message' in message_data:
            print("🔓 Descifrando mensaje...")
            decrypted_message = recipient['encryption'].decrypt_message(
                message_data['encrypted_message']
            )
        
        # Verificar firma
        print("🔍 Verificando autenticidad...")
        signature_valid = recipient['signature'].verify_signature(
            message_data['signature'],
            sender['keys'].public_key,
            verbose=False
        )
        
        result = {
            'message_id': message_id,
            'sender': sender_name,
            'message': decrypted_message,
            'timestamp': message_data['timestamp'],
            'message_type': message_data['message_type'],
            'signature_valid': signature_valid,
            'confidential': message_data['confidential']
        }
        
        print(f"💬 Mensaje: '{decrypted_message}'")
        print(f"✅ Firma: {'VÁLIDA' if signature_valid else 'INVÁLIDA'}")
        
        return result
    
    def audit_communications(self, auditor_name):
        """
        Realiza una auditoría de las comunicaciones (para compliance)
        
        Args:
            auditor_name (str): Nombre del auditor
        
        Returns:
            dict: Reporte de auditoría
        """
        if auditor_name not in self.users:
            raise ValueError(f"Auditor '{auditor_name}' no encontrado")
        
        auditor = self.users[auditor_name]
        
        print(f"\n🔍 Iniciando auditoría por {auditor_name}")
        print("="*50)
        
        audit_report = {
            'auditor': auditor_name,
            'audit_date': datetime.now().isoformat(),
            'total_messages': len(self.message_log),
            'users_audited': len(self.users),
            'messages_by_type': {},
            'security_summary': {
                'total_encrypted': 0,
                'total_signed': 0,
                'signature_failures': 0
            },
            'user_activity': {},
            'recommendations': []
        }
        
        # Analizar mensajes
        for msg in self.message_log:
            msg_type = msg['message_type']
            audit_report['messages_by_type'][msg_type] = audit_report['messages_by_type'].get(msg_type, 0) + 1
            
            if msg['confidential']:
                audit_report['security_summary']['total_encrypted'] += 1
            
            if 'signature' in msg:
                audit_report['security_summary']['total_signed'] += 1
                
                # Verificar integridad de la firma
                sender = self.users[msg['sender']]
                signature_valid = auditor['signature'].verify_signature(
                    msg['signature'],
                    sender['keys'].public_key,
                    verbose=False
                )
                
                if not signature_valid:
                    audit_report['security_summary']['signature_failures'] += 1
        
        # Analizar actividad por usuario
        for user_name, user_data in self.users.items():
            audit_report['user_activity'][user_name] = {
                'role': user_data['role'],
                'messages_sent': len(user_data['messages_sent']),
                'messages_received': len(user_data['messages_received']),
                'has_certificate': user_data['certificate'] is not None
            }
        
        # Generar recomendaciones
        if audit_report['security_summary']['signature_failures'] > 0:
            audit_report['recommendations'].append("🚨 Se detectaron fallos en firmas digitales")
        
        if audit_report['security_summary']['total_encrypted'] < audit_report['total_messages']:
            unencrypted = audit_report['total_messages'] - audit_report['security_summary']['total_encrypted']
            audit_report['recommendations'].append(f"⚠️  {unencrypted} mensajes no cifrados encontrados")
        
        if all(not user['has_certificate'] for user in audit_report['user_activity'].values()):
            audit_report['recommendations'].append("📜 Considerar implementar certificados para todos los usuarios")
        
        if len(audit_report['recommendations']) == 0:
            audit_report['recommendations'].append("✅ No se encontraron problemas de seguridad")
        
        # Mostrar reporte
        self._display_audit_report(audit_report)
        
        return audit_report
    
    def _display_audit_report(self, report):
        """
        Muestra el reporte de auditoría de forma legible
        """
        print(f"📋 REPORTE DE AUDITORÍA - {report['audit_date'][:19]}")
        print("="*50)
        
        print(f"\n📊 ESTADÍSTICAS GENERALES:")
        print(f"   👥 Usuarios registrados: {report['users_audited']}")
        print(f"   📧 Mensajes totales: {report['total_messages']}")
        
        print(f"\n🔒 SEGURIDAD:")
        sec = report['security_summary']
        print(f"   🔐 Mensajes cifrados: {sec['total_encrypted']}")
        print(f"   ✍️  Mensajes firmados: {sec['total_signed']}")
        print(f"   ❌ Fallos de firma: {sec['signature_failures']}")
        
        print(f"\n📈 TIPOS DE MENSAJE:")
        for msg_type, count in report['messages_by_type'].items():
            print(f"   📋 {msg_type}: {count}")
        
        print(f"\n👥 ACTIVIDAD POR USUARIO:")
        for user, activity in report['user_activity'].items():
            print(f"   👤 {user} ({activity['role']}):")
            print(f"      📤 Enviados: {activity['messages_sent']}")
            print(f"      📥 Recibidos: {activity['messages_received']}")
            cert_status = "✅" if activity['has_certificate'] else "❌"
            print(f"      📜 Certificado: {cert_status}")
        
        print(f"\n💡 RECOMENDACIONES:")
        for rec in report['recommendations']:
            print(f"   {rec}")
    
    def _get_key_fingerprint(self, public_key):
        """
        Genera una huella dactilar de la clave pública
        """
        from cryptography.hazmat.primitives import serialization
        import hashlib
        
        public_bytes = public_key.public_bytes(
            encoding=serialization.Encoding.DER,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        return hashlib.sha256(public_bytes).hexdigest()[:16]
    
    def demonstrate_enterprise_scenario(self):
        """
        Demuestra un escenario empresarial completo
        """
        print("\n" + "="*70)
        print("🏢 CASO PRÁCTICO: SISTEMA DE MENSAJERÍA EMPRESARIAL SEGURA")
        print("="*70)
        
        # Configurar CA de la empresa
        self.setup_company_ca()
        
        # Registrar usuarios
        print("\n👥 REGISTRANDO USUARIOS DE LA EMPRESA")
        print("-" * 40)
        
        self.register_user("Alice", "CEO", "Dirección")
        self.register_user("Bob", "CFO", "Finanzas")
        self.register_user("Carol", "Auditor", "Compliance")
        self.register_user("David", "Desarrollador", "TI")
        
        # Simular comunicaciones empresariales
        print("\n📧 SIMULANDO COMUNICACIONES EMPRESARIALES")
        print("-" * 45)
        
        # Alice (CEO) envía información financiera confidencial a Bob (CFO)
        msg1 = self.send_secure_message(
            "Alice", "Bob",
            "Las ventas del Q3 fueron $2.5M. Prepara el reporte para la junta directiva.",
            "financiero", 
            confidential=True
        )
        
        # Bob responde con análisis
        msg2 = self.send_secure_message(
            "Bob", "Alice", 
            "Reporte listo. Margen de utilidad del 18%. Excelentes resultados.",
            "financiero",
            confidential=True
        )
        
        # Alice envía comunicado general (no confidencial)
        msg3 = self.send_secure_message(
            "Alice", "David",
            "Felicitaciones por el lanzamiento exitoso del nuevo sistema.",
            "felicitacion",
            confidential=False
        )
        
        # Carol (Auditor) envía reporte de compliance
        msg4 = self.send_secure_message(
            "Carol", "Alice",
            "Auditoría completada. Todos los controles de seguridad funcionan correctamente.",
            "compliance",
            confidential=True
        )
        
        # Demostrar lectura de mensajes
        print("\n📬 LECTURA DE MENSAJES")
        print("-" * 25)
        
        # Bob lee el mensaje de Alice
        self.read_secure_message("Bob", msg1['id'])
        
        # Alice lee la respuesta de Bob
        self.read_secure_message("Alice", msg2['id'])
        
        # David lee la felicitación
        self.read_secure_message("David", msg3['id'])
        
        # Auditoría de compliance
        print("\n🔍 AUDITORÍA DE COMPLIANCE")
        print("-" * 30)
        
        audit_report = self.audit_communications("Carol")
        
        # Mostrar resumen final
        print("\n" + "="*70)
        print("📊 RESUMEN DEL CASO PRÁCTICO")
        print("="*70)
        
        total_users = len(self.users)
        total_messages = len(self.message_log)
        encrypted_msgs = sum(1 for msg in self.message_log if msg['confidential'])
        
        print(f"👥 Usuarios activos: {total_users}")
        print(f"📧 Mensajes intercambiados: {total_messages}")
        print(f"🔐 Mensajes cifrados: {encrypted_msgs}/{total_messages}")
        print(f"✍️  Todas las comunicaciones firmadas digitalmente")
        print(f"📜 Todos los usuarios con certificados de CA empresarial")
        
        print(f"\n🎯 BENEFICIOS DEMOSTRADOS:")
        print(f"   🔒 Confidencialidad: Solo destinatarios pueden leer mensajes")
        print(f"   ✅ Autenticidad: Firmas verifican identidad del remitente")
        print(f"   🛡️  Integridad: Cualquier modificación es detectada")
        print(f"   📋 No repudio: Los emisores no pueden negar haber enviado mensajes")
        print(f"   🔍 Auditoría: Trazabilidad completa para compliance")
        
        return audit_report


def main():
    """
    Función principal del caso práctico
    """
    print("🚀 INICIANDO CASO PRÁCTICO DE CRIPTOGRAFÍA EMPRESARIAL")
    
    # Crear el sistema de mensajería
    messaging_system = SecureMessagingSystem("TechCorp Solutions")
    
    # Ejecutar el escenario completo
    audit_report = messaging_system.demonstrate_enterprise_scenario()
    
    print("\n✅ CASO PRÁCTICO COMPLETADO EXITOSAMENTE")
    print("🎓 Has visto en acción todos los conceptos de criptografía de clave pública:")
    print("   • Generación de llaves RSA")
    print("   • Cifrado y descifrado asimétrico")  
    print("   • Firmas digitales")
    print("   • Cadena de confianza (CA)")
    print("   • Auditoría y compliance")
    
    # Guardar logs del ejemplo
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    
    with open(f"{log_dir}/enterprise_audit_report.json", 'w', encoding='utf-8') as f:
        json.dump(audit_report, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Reporte de auditoría guardado en: {log_dir}/enterprise_audit_report.json")


if __name__ == "__main__":
    main()