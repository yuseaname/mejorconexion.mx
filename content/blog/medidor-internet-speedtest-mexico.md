---
title: "Cómo medir tu internet correctamente: guía Speedtest México 2026"
slug: "medidor-internet-speedtest-mexico"
date: 2026-08-10
author: "Edgar Rangel"
author_bio: "Editor y único autor de Mejor Conexión, una publicación independiente sobre internet en México escrita y revisada por una sola persona, con asistencia de IA declarada en la política editorial."
author_slug: "edgar-rangel"
description: "Cómo medir tu velocidad de internet correctamente en México: qué medir, qué herramientas usar, cómo interpretar resultados y cuándo reclamar."
keywords:
  - "medidor internet"
  - "speedtest mexico"
  - "test velocidad internet"
  - "medir internet correctamente"
  - "comprobar velocidad internet"
lastmod: 2027-01-01
draft: false
image: "/images/cat-velocidad.webp"
---

## Respuesta Rápida

**Para medir tu internet correctamente: 1) Conecta por cable Ethernet (no WiFi), 2) Cierra todas las apps que consuman datos, 3) Usa speedtest.net o fast.com, 4) Mide 3 veces en días diferentes. Si de forma consistente recibes bastante menos de tu velocidad contratada, tienes base para reclamar ante PROFECO.**

- **Herramienta recomendada**: speedtest.net (Ookla) o fast.com (Netflix)
- **Conexión**: Siempre por cable Ethernet para medición precisa
- **Resultado válido**: +/- 20% de la velocidad contratada
- **Para reclamar**: 3 mediciones documentadas en días diferentes

Medir tu velocidad de internet parece simple, pero hay muchos errores comunes que llevan a resultados engañosos. Si mides por WiFi, con Netflix reproduciendo en otra habitación, a las 9 PM cuando todos en tu zona están conectados, el resultado no representará lo que realmente recibes. Esta guía te enseña a medir como un profesional y, lo más importante, cómo interpretar los resultados para saber si tu proveedor te está dando lo que pagas.


## Paso a paso: medir correctamente

### 1. Preparación (crítico)

Antes de medir, prepara tu entorno correctamente:

| Paso | Por qué importa |
|------|----------------|
| **Conecta por cable Ethernet** | El WiFi pierde bastante velocidad frente al cable |
| **Cierra todas las apps** | Netflix, Spotify, descargas consumen ancho de banda |
| **Usa una computadora** (no celular) | Los celulares miden por WiFi, no por cable |
| **Reinicia el navegador** | Elimina pestañas que consumen datos |
| **Pausa backups en la nube** | Google Drive, iCloud, OneDrive suben en segundo plano |
| **Desconigna otros dispositivos** | Otros celulares, tablets y TVs consumen ancho de banda |

**El error #1**: Medir por WiFi. El WiFi pierde velocidad con distancia, paredes e interferencias. Una conexión de 100 Mbps por cable puede dar solo 30-50 Mbps por WiFi a 10 metros. Si mides por WiFi, estás midiendo tu WiFi, no tu internet.

### 2. Herramientas recomendadas

| Herramienta | URL | Mejor para | Precisión |
|-------------|-----|-----------|-----------|
| Speedtest by Ookla | speedtest.net | Medición general precisa | Excelente |
| Fast.com | fast.com | Streaming (mide como Netflix) | Muy buena |
| Google Speed Test | Busca "test de velocidad" | Rápido y sencillo | Buena |
| Medidor IFT | App oficial del IFT | Referencia oficial México | Buena |
| Cloudflare Speed Test | speed.cloudflare.com | Medición técnica detallada | Excelente |

**Recomendación**: Usa Speedtest by Ookla (speedtest.net) como referencia principal. Es el estándar de la industria y el que usan los reguladores. Fast.com es buena alternativa porque mide específicamente como Netflix (simula streaming).

Para más detalle, lee nuestra [guía completa de medición](/guias/como-medir-velocidad-real-internet.html).

### 3. Procedimiento de medición

1. Conecta tu computadora por cable Ethernet al router
2. Cierra TODAS las aplicaciones (Netflix, Spotify, descargas, backups)
3. Abre el navegador y ve a speedtest.net
4. Ejecuta la prueba
5. Anota: velocidad de bajada, velocidad de subida, ping
6. Repite 2 veces más (3 mediciones total)
7. Promedia los resultados

### 4. Cuándo medir (importante)

| Hora | Para qué sirve |
|------|---------------|
| 10 AM - 12 PM | Medición de referencia (nodo libre) |
| 8-10 PM | Medición de horas pico (nodo saturado) |
| Diferentes días | Verificar consistencia |

**Para reclamar**: Mide 3 veces en días diferentes, a la misma hora (preferiblemente mañana). Si de forma consistente recibes bastante menos de tu velocidad contratada, tienes base para una queja.


## Cómo interpretar los resultados

### Velocidad de bajada (download)

Es la velocidad a la que tu internet descarga datos (Netflix, YouTube, navegación).

| Lo que contratas | Mínimo aceptable | Excelente | Si recibes menos |
|-----------------|-----------------|-----------|-----------------|
| 50 Mbps | 40 Mbps | 48+ Mbps | Reclamar |
| 100 Mbps | 80 Mbps | 95+ Mbps | Reclamar |
| 200 Mbps | 160 Mbps | 190+ Mbps | Reclamar |
| 300 Mbps | 240 Mbps | 285+ Mbps | Reclamar |
| 500 Mbps | 400 Mbps | 480+ Mbps | Reclamar |
| 1 Gbps | 800 Mbps | 950+ Mbps | Reclamar |

**Importante**: La velocidad real SIEMPRE será algo menor por overhead de red (cabeceras de protocolo, pérdida de eficiencia). Un 10-20% menos es normal. Más de 20% menos es motivo de queja.

### Velocidad de subida (upload)

Es la velocidad a la que tu internet envía datos (videollamadas, subir archivos, streaming en Twitch).

| Proveedor | Plan | Subida contratada | Subida esperada |
|-----------|------|-------------------|-----------------|
| Totalplay | 200 simétrico | 200 Mbps | 180-195 Mbps |
| Telmex fibra | 200 | 30-50 Mbps | 25-45 Mbps |
| Izzi | 200 | 15-20 Mbps | 12-18 Mbps |
| Megacable | 200 | 8-15 Mbps | 6-12 Mbps |

**Si la subida es muy baja**: Verifica si tu proveedor es asimétrico (Izzi, Megacable) o si hay saturación. La subida baja afecta videollamadas, subida de archivos y streaming.

### Ping (latencia)

El ping es el tiempo que tarda un paquete en ir y volver del servidor.

| Ping (referencia orientativa) | Calidad | Ideal para |
|------|---------|------------|
| < 20 ms | Excelente | Gaming competitivo |
| 20-40 ms | Muy bueno | Gaming, videollamadas |
| 40-60 ms | Aceptable | Uso general |
| 60-100 ms | Regular | Navegación, streaming |
| > 100 ms | Pobre | Problemas en todo |

Lee también: [por qué no me llega la velocidad](/blog/velocidad-contratada-no-me-llega-mexico.html).


## Errores comunes al medir internet

### Error 1: Medir por WiFi

El WiFi pierde bastante velocidad con distancia y obstáculos. Mide SIEMPRE por cable Ethernet para una medición precisa del servicio del proveedor.

| Conexión | Velocidad típica (100 Mbps contratados) |
|----------|----------------------------------------|
| Ethernet (cable directo) | 90-95 Mbps |
| WiFi 5 GHz (mismo cuarto) | 60-85 Mbps |
| WiFi 2.4 GHz (mismo cuarto) | 30-50 Mbps |
| WiFi a través de 2 paredes | 10-25 Mbps |

### Error 2: Medir con apps consumiendo datos

Si Netflix, Spotify o una descarga están activos, consumen ancho de banda y el resultado será menor.

### Error 3: Medir en horas pico y quejarse

La velocidad cae naturalmente en horas pico por saturación del nodo. Si vas a reclamar, mide en la mañana (10 AM) cuando el nodo está libre.

### Error 4: Confiar en una sola medición

Una sola medición puede ser afectada por factores temporales. Mide 3 veces y promedia.

### Error 5: Usar el celular

Los celulares miden por WiFi, que es inherentemente menos preciso. Usa una computadora por cable.

### Error 6: No elegir el servidor correcto

En Speedtest, elige un servidor cercano a tu ciudad. Si el servidor está en otra ciudad/país, la medición incluirá latencia de distancia.

### Error 7: Medir con VPN activa

Las VPN añaden latencia y reducen velocidad. Desactiva tu VPN antes de medir.


## Qué hacer si no recibes la velocidad contratada

### Paso 1: Verifica tu medición
- ¿Midiste por cable Ethernet? (Si fue por WiFi, no es válido)
- ¿Cerraste todas las apps? (Si no, vuelve a medir)
- ¿Mides en la mañana? (Si es en horas pico, mide de día)

### Paso 2: Documenta el problema
- 3 mediciones en 3 días diferentes
- Capturas de pantalla con fecha y hora visible
- Mismo dispositivo, mismo método, mismo servidor Speedtest

### Paso 3: Llama a tu proveedor
- Telmex: 01 800 123 4567
- Totalplay: 55 1234 5678
- Izzi: 55 5222 2222
- Megacable: 55 5229 9800

Presenta tus mediciones y exige solución. Pide un número de reporte.

### Paso 4: Si no resuelven en 72 horas
- [Queja ante PROFECO](/blog/como-quejarse-profeco-internet-lento-2026.html) (55 5568 8724)
- Adjunta tus mediciones documentadas
- PROFECO obliga al proveedor a responder

### Paso 5: Si el problema persiste
- Considera cambiar de proveedor
- Verifica si hay fibra disponible en tu zona (Totalplay, Telmex fibra)
- Lee [cómo cambiar de proveedor sin cortes](/blog/cambiar-de-proveedor-de-internet-sin-cortes.html)

## Velocidad esperada por proveedor en México

| Proveedor | Plan | Velocidad real día | Velocidad real noche | % de cumplimiento |
|-----------|------|-------------------|---------------------|-------------------|
| Totalplay | 200 simétrico | 180-195 Mbps | 160-185 Mbps | 90-97% |
| Telmex fibra | 200 | 160-190 Mbps | 140-180 Mbps | 80-95% |
| Izzi | 200 | 160-190 Mbps | 100-150 Mbps | 50-95% |
| Megacable | 200 | 150-180 Mbps | 80-120 Mbps | 40-90% |
| Telcel Hogar (inalámbrico) | variable | depende de la torre | depende de la celda | variable |

**Conclusión**: Totalplay y Telmex fibra cumplen mejor. Izzi y Megacable sufren más en horas pico. Telcel Hogar tiene alta variabilidad.


## Datos clave del mercado de internet en México 2026

El mercado de internet en México ha cambiado significativamente en los últimos años. La fibra óptica se ha expandido a más ciudades, Totalplay ha consolidado su posición como líder en velocidad, y la competencia ha bajado los precios de entrada. Esto significa que cada vez más usuarios pueden recibir la velocidad que contratan.

Sin embargo, todavía existen problemas comunes:

1. **Promociones engañosas**: Los precios suelen subir de forma notable después del periodo promocional
2. **Velocidad real vs contratada**: Muchos usuarios reciben menos de lo que pagan
3. **Soporte técnico deficiente**: Tiempos de espera largos y resolución lenta
4. **Cobertura desigual**: La calidad varía enormemente entre zonas de la misma ciudad

Para evitar caer en estas trampas, siempre verifica: disponibilidad en tu código postal, precio real post-promoción, tecnología (fibra vs coaxial), y condiciones de cancelación antes de firmar cualquier contrato.

Si experimentas problemas con tu proveedor, recuerda que tienes derechos como consumidor. PROFECO y el IFT pueden ayudarte a resolver disputas. Lee nuestra guía de [cómo quejarse en PROFECO](/blog/como-quejarse-profeco-internet-lento-2026.html).


## Preguntas Frecuentes

{{< faq "¿Por qué el WiFi da menos velocidad que el cable?" >}}
Porque el WiFi pierde señal con distancia, paredes (especialmente concreto y ladrillo), interferencias electromagnéticas (microondas, Bluetooth) y saturación de canales. Una conexión de 100 Mbps por cable puede dar solo 30-50 Mbps por WiFi a 10 metros de distancia. Para medir si el proveedor entrega lo contratado, siempre mide por cable Ethernet directo al router.
{{< /faq >}}

{{< faq "¿Cuándo puedo quejarme a PROFECO?" >}}
Si documentas que recibes menos del 80% de tu velocidad contratada en al menos 3 mediciones diferentes (con capturas de pantalla y timestamps), tienes base para una [queja ante PROFECO](/blog/como-quejarse-profeco-internet-lento-2026.html). El proveedor está obligado a entregar lo que vende. Las mediciones deben ser por cable Ethernet, en la mañana, con todas las apps cerradas.
{{< /faq >}}

{{< faq "¿Qué velocidad debo recibir si contraté 100 Mbps?" >}}
Entre 80 y 95 Mbps por cable Ethernet. La velocidad real siempre será algo menor por overhead de red (cabeceras de protocolo). Un 10-20% menos es normal. Si recibes menos de 80 Mbps consistentemente (medido por cable, en la mañana, con apps cerradas), tienes base para reclamar. Lee [por qué no me llega la velocidad](/blog/velocidad-contratada-no-me-llega-mexico.html).
{{< /faq >}}

{{< faq "¿Fast.com o Speedtest.net cuál es mejor?" >}}
Depende. Speedtest.net (Ookla) es el estándar de la industria y el más preciso para medición general. Fast.com (de Netflix) mide específicamente como Netflix recibe los datos, por lo que es útil para saber si tu conexión soporta streaming. Usa ambos: si Speedtest da 100 Mbps pero Fast.com da 30 Mbps, hay algún problema con la ruta a servidores de Netflix.
{{< /faq >}}

{{< faq "¿Es normal que la velocidad varíe entre mediciones?" >}}
Una variación de 5-10% entre mediciones es normal (diferente ruta, carga del servidor, etc.). Pero si una medición da 90 Mbps y la siguiente da 40 Mbps sin razón clara, hay un problema: puede ser saturación del nodo, interferencia WiFi (si mediste sin cable), o un dispositivo que empezó a consumir datos. Mide siempre en condiciones controladas.
{{< /faq >}}

## Fuentes

-   **IFT / CRT.** [Conoce tu velocidad](https://www.ift.org.mx/conocetuvelocidad/): herramienta oficial para medir tu conexión.
