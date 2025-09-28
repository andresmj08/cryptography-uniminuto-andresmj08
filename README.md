# 🔐 Proyecto Académico: Criptografía de Clave Pública con RSA

## 📋 Descripción

Este proyecto implementa un sistema completo de **criptografía de clave pública** usando el algoritmo **RSA** en Python. Diseñado como material educativo para comprender los conceptos fundamentales de la criptografía asimétrica, incluyendo generación de llaves, cifrado/descifrado, firmas digitales y casos de uso prácticos.

## 🎯 Objetivos del Proyecto

- **Educativo**: Enseñar conceptos de criptografía de clave pública
- **Práctico**: Implementar algoritmos RSA funcionales
- **Completo**: Cubrir todos los aspectos desde teoría hasta aplicación
- **Interactivo**: Proporcionar ejemplos ejecutables y demostraciones

## 🏗️ Estructura del Proyecto

```
Python Project Keys Crypto/
├── 📁 keys/                    # Directorio para llaves generadas
├── 📁 logs/                    # Logs y reportes de auditoría
├── 🔑 key_manager.py          # Gestión de llaves RSA
├── 🔐 encryption.py           # Cifrado y descifrado
├── ✍️ digital_signature.py    # Firmas digitales
├── 🏢 enterprise_case_study.py # Caso práctico empresarial
├── 📚 educational_examples.py  # Ejemplos educativos
└── 📖 README.md               # Esta documentación
```

## 🚀 Instalación y Configuración

### Prerrequisitos

- Python 3.8+ instalado
- pip (gestor de paquetes de Python)

### Instalación de Dependencias

```bash
pip install cryptography pycryptodome
```

### Verificación de la Instalación

```bash
python key_manager.py
```

## 📚 Marco Teórico

### ¿Qué es la Criptografía de Clave Pública?

La **criptografía de clave pública** (también conocida como criptografía asimétrica) es un sistema criptográfico que utiliza un **par de llaves matemáticamente relacionadas**:

- **🔐 Llave Privada**: Secreta, solo conocida por su propietario
- **🔑 Llave Pública**: Puede compartirse libremente

### Principios Fundamentales

#### 1. **Confidencialidad** 
- Lo que se cifra con la llave **pública** solo se puede descifrar con la llave **privada**
- Permite enviar mensajes seguros sin compartir secretos previamente

#### 2. **Autenticidad e Integridad**
- Lo que se cifra con la llave **privada** solo se puede descifrar con la llave **pública**
- Permite crear **firmas digitales** para verificar identidad y detectar modificaciones

#### 3. **No Repudio**
- Solo el dueño de la llave privada puede generar firmas válidas
- El firmante no puede negar haber firmado un documento

### El Algoritmo RSA

**RSA** (Rivest-Shamir-Adleman) es el algoritmo de clave pública más utilizado, basado en:

- **Problema matemático**: Dificultad de factorizar números enteros muy grandes
- **Tamaños recomendados**: 2048 bits (mínimo), 4096 bits (alta seguridad)
- **Aplicaciones**: TLS/SSL, firmas digitales, intercambio de llaves

## 🔧 Guía de Uso

### 1. Generación de Llaves

```python
from key_manager import RSAKeyManager

# Crear gestor de llaves
key_manager = RSAKeyManager()

# Generar par de llaves RSA
private_key, public_key = key_manager.generate_keys(2048)

# Guardar llaves en archivos
key_manager.save_private_key("mi_llave_privada.pem", "mi_password")
key_manager.save_public_key("mi_llave_publica.pem")
```

### 2. Cifrado y Descifrado

```python
from encryption import RSAEncryption

# Crear sistema de cifrado
encryption = RSAEncryption(key_manager)

# Cifrar mensaje
mensaje = "Este es un mensaje secreto"
mensaje_cifrado = encryption.encrypt_message(mensaje)

# Descifrar mensaje
mensaje_descifrado = encryption.decrypt_message(mensaje_cifrado)
```

### 3. Firmas Digitales

```python
from digital_signature import DigitalSignature

# Crear sistema de firmas
signature = DigitalSignature(key_manager)

# Firmar documento
documento = "Documento importante a firmar"
documento_firmado = signature.sign_message(documento)

# Verificar firma
es_valida = signature.verify_signature(documento_firmado)
```

## 🧪 Ejemplos Educativos

El proyecto incluye ejemplos interactivos para aprender paso a paso:

```bash
python educational_examples.py
```

**Ejemplos disponibles:**
1. 📖 Conceptos básicos de llaves RSA
2. 🔐 Cifrado y descifrado básico  
3. ✍️ Firmas digitales para autenticidad
4. 🔐✍️ Comunicación segura completa
5. ⚖️ RSA vs Criptografía simétrica

## 🏢 Caso Práctico Empresarial

Simulación de un sistema de mensajería empresarial seguro:

```bash
python enterprise_case_study.py
```

**Características del caso práctico:**
- 👥 Múltiples usuarios con diferentes roles
- 🏛️ Autoridad Certificadora (CA) empresarial
- 📧 Mensajería cifrada y firmada
- 🔍 Auditoría y compliance
- 📊 Reportes de seguridad

## 📊 Comparativa: RSA vs Criptografía Simétrica

| Aspecto | 🔑 RSA (Asimétrica) | 🔐 AES (Simétrica) |
|---------|---------------------|---------------------|
| **Velocidad** | ❌ Lenta (~1000x) | ✅ Muy rápida |
| **Distribución de llaves** | ✅ No requiere canal seguro | ❌ Requiere canal seguro |
| **Escalabilidad** | ✅ O(n) llaves | ❌ O(n²) llaves |
| **Firmas digitales** | ✅ Nativo | ❌ Requiere esquemas adicionales |
| **Tamaño del mensaje** | ❌ Limitado por llave | ✅ Sin límites prácticos |
| **Uso de recursos** | ❌ Alto | ✅ Bajo |
| **Resistencia cuántica** | ❌ Vulnerable | ✅ Resistente (llaves grandes) |

### 🔄 Solución Híbrida (HTTPS/TLS)

En la práctica, se combinan ambos enfoques:
1. **RSA** para intercambio seguro de llaves
2. **AES** para cifrado masivo de datos  
3. **RSA** para firmas digitales

## ⚡ Ventajas del Criptosistema RSA

### ✅ Ventajas

1. **Distribución de llaves simplificada**
   - No necesitas canales seguros previos
   - Las llaves públicas pueden compartirse libremente

2. **Firmas digitales nativas**
   - Autenticación, integridad y no repudio
   - Base legal para documentos electrónicos

3. **Escalabilidad**
   - Cada usuario necesita solo un par de llaves
   - Comunicación segura con cualquier persona

4. **Infraestructura establecida**
   - Base de PKI (Public Key Infrastructure)
   - Estándar en protocolos de internet

### ❌ Desventajas

1. **Rendimiento**
   - Hasta 1000x más lento que AES
   - Alto consumo computacional

2. **Limitaciones de tamaño**
   - Mensajes limitados por el tamaño de la llave
   - Necesita fragmentación para datos grandes

3. **Gestión de llaves**
   - Verificación de autenticidad de llaves públicas
   - Necesidad de infraestructura PKI

4. **Vulnerabilidad cuántica**
   - Los algoritmos cuánticos pueden romper RSA
   - Necesidad de migrar a criptografía post-cuántica

## 🛠️ Recomendaciones de Implementación

### 🔐 Seguridad

1. **Tamaños de llave mínimos**:
   - ✅ RSA-2048: Recomendado para uso actual
   - ✅ RSA-4096: Para alta seguridad o CA
   - ❌ RSA-1024: Obsoleto e inseguro

2. **Gestión de llaves privadas**:
   - Proteger con contraseñas fuertes
   - Almacenar en Hardware Security Modules (HSM) si es posible
   - Implementar rotación periódica

3. **Validación de entrada**:
   - Verificar integridad de llaves públicas
   - Implementar certificados digitales
   - Usar timestamps en firmas

### ⚡ Rendimiento

1. **Usar sistemas híbridos**:
   - RSA solo para intercambio de llaves
   - AES para cifrado masivo de datos

2. **Optimizaciones**:
   - Reutilizar sesiones de llaves
   - Implementar caché de verificación
   - Usar hardware de aceleración si está disponible

## 🧪 Ejecutar Demostraciones

### Demo Rápida
```bash
# Generar llaves y mostrar información
python key_manager.py

# Demostrar cifrado básico
python encryption.py

# Mostrar firmas digitales
python digital_signature.py
```

### Ejemplos Educativos Interactivos
```bash
# Ejemplos paso a paso
python educational_examples.py
```

### Caso Práctico Completo
```bash
# Simulación empresarial
python enterprise_case_study.py
```

## 📈 Casos de Uso Prácticos

### 1. **Comunicaciones Empresariales**
- Email cifrado y firmado
- Documentos legales digitales
- Contratos inteligentes

### 2. **Comercio Electrónico**
- Protección de datos de pago
- Autenticación de merchants
- Certificados SSL/TLS

### 3. **Gobierno Digital**
- Documentos oficiales digitales
- Voto electrónico
- Identificación digital

### 4. **Desarrollo de Software**
- Firma de código
- Actualizaciones seguras
- Distribución de software

## 🔍 Análisis de Seguridad

### Amenazas Principales

1. **Ataques a la implementación**
   - Side-channel attacks
   - Timing attacks
   - Fault injection

2. **Gestión inadecuada de llaves**
   - Llaves débiles o comprometidas
   - Almacenamiento inseguro
   - Distribución no verificada

3. **Ataques criptográficos**
   - Factorización de números grandes
   - Ataques de texto elegido
   - Computación cuántica (futuro)

### Mitigaciones

1. **Implementaciones seguras**
   - Usar bibliotecas criptográficas establecidas
   - Implementar padding seguro (OAEP, PSS)
   - Protección contra ataques de canal lateral

2. **Gestión robusta de llaves**
   - Generación de números aleatorios seguros
   - Almacenamiento seguro (HSM)
   - Rotación periódica de llaves

## 🔬 Extensiones Futuras

### Mejoras Posibles

1. **Criptografía Post-Cuántica**
   - Implementar algoritmos resistentes a computación cuántica
   - CRYSTALS-Kyber para intercambio de llaves
   - CRYSTALS-Dilithium para firmas digitales

2. **Optimizaciones de Rendimiento**
   - Implementar aceleración por hardware
   - Paralelización de operaciones
   - Caché inteligente de operaciones

3. **Funcionalidades Adicionales**
   - Esquemas de umbral (threshold cryptography)
   - Cifrado de identidad (IBE)
   - Firma ciega (blind signatures)

## 🐛 Resolución de Problemas

### Problemas Comunes

1. **Error de instalación de cryptography**
   ```bash
   # En Windows
   pip install --upgrade pip
   pip install cryptography
   
   # En Linux/Mac
   sudo apt-get install build-essential libffi-dev
   pip install cryptography
   ```

2. **Error de permisos en archivos de llaves**
   ```bash
   # Verificar permisos
   chmod 600 mi_llave_privada.pem
   chmod 644 mi_llave_publica.pem
   ```

3. **Problemas de rendimiento**
   - Usar llaves de 2048 bits para desarrollo
   - Implementar sistema híbrido para datos grandes
   - Considerar optimizaciones de hardware

## 📖 Referencias y Recursos Adicionales

### Documentación Técnica
- [RFC 3447 - PKCS #1 v2.1: RSA Cryptography Specifications](https://tools.ietf.org/html/rfc3447)
- [NIST Special Publication 800-57](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf)
- [Cryptography Library Documentation](https://cryptography.io/)

### Libros Recomendados
- "Applied Cryptography" by Bruce Schneier
- "Cryptography Engineering" by Ferguson, Schneier & Kohno
- "Introduction to Modern Cryptography" by Katz & Lindell

### Herramientas Útiles
- OpenSSL para operaciones criptográficas
- Wireshark para análisis de protocolos
- NIST Cryptographic Toolkit

## 👨‍💻 Autor

**Proyecto Académico - Criptografía de Clave Pública**

Desarrollado como material educativo para el aprendizaje de conceptos fundamentales de criptografía asimétrica y sus aplicaciones prácticas.

## 📄 Licencia

Este proyecto es de uso educativo y está disponible para aprendizaje y referencia académica.

---

## 🎯 Conclusión

Este proyecto proporciona una implementación completa y educativa de criptografía de clave pública usando RSA. A través de ejemplos prácticos, casos de uso reales y documentación detallada, los estudiantes pueden comprender tanto los aspectos teóricos como las aplicaciones prácticas de esta tecnología fundamental en la seguridad informática moderna.

**¡Esperamos que este proyecto te ayude a dominar los conceptos de criptografía de clave pública!** 🚀🔐