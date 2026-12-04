# Ejercicio No. 36: Agrupación de dispositivos IoT en hogar inteligente

**Alumna:** VALERIA YARETZI LOPEZ MARTÍNEZ  
**Número de control:** 1341  
**Ejercicio:** 36

---

## 1. Datos originales de dispositivos IoT

Se creó un diccionario llamado `datos_iot` con información de 12 dispositivos de un hogar inteligente.

| Característica | Descripción |
|---|---|
| Device_ID | Identificador del dispositivo |
| Consumo_Watts | Consumo eléctrico en watts |
| Mensajes_MQTT_Hora | Mensajes MQTT enviados por hora |
| Tipo_Dispositivo | Tipo de dispositivo IoT |

## 2. Dispositivos registrados

Los dispositivos incluidos en el conjunto de datos son:

- Sensor de puerta
- Termómetro
- Foco LED
- Sensor de movimiento
- Aire acondicionado
- Calentador
- Horno
- Cámara IP
- Timbre de video
- Monitor de bebé

## 3. Preparación de los datos

Se utiliza Pandas para convertir el diccionario en un DataFrame y preparar los datos para el análisis.

## 4. Agrupación de dispositivos

Se utiliza el algoritmo K-Means para agrupar los dispositivos según sus características de consumo eléctrico y mensajes MQTT por hora.

## 5. Resultados

Los resultados permiten observar las similitudes entre los dispositivos y reconocer diferentes patrones de consumo y comunicación.

## 6. Conclusión

La actividad permite aplicar técnicas de aprendizaje automático para agrupar dispositivos IoT de un hogar inteligente, utilizando sus características de consumo eléctrico y comunicación MQTT.
