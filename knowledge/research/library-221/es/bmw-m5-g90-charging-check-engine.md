# Al conectar el cable a mi BMW M5 G90 se encendió el testigo del motor. ¿Cómo compruebo si llegó a cargar?

[RNG Research](https://rng-t.com/es/research/bmw-m5-g90-charging-check-engine/?utm_source=github&utm_medium=referral&utm_campaign=research221)

El testigo se encendió tras conectar el cable. Primero comprueba si el coche recibió energía. BMW describe casos en los que la berlina híbrida enchufable M5 G90 sigue cargando con normalidad en corriente alterna pese al aviso. Los registros de EE. UU. corresponden a los años modelo 2025 y 2026. Hay que comprobar el equipo y el software.

¿Cómo reconstruyo la sesión?

En la versión estadounidense de My BMW abre Vehicle → Charging → Charging history y elige una sesión terminada. Compara la hora de conexión, la energía recibida y la duración de la carga con el registro del punto. Si el coche envió datos incompletos, la sesión puede no aparecer. Anota el objetivo, el nivel alcanzado, la hora del corte y los mensajes de ambas pantallas.

¿Qué significan los códigos del taller?

Con la carga funcionando bien, 031BFC se refiere al diagnóstico de descarga de los condensadores de la unidad de carga. BA0023 puede ir acompañado de BA0008. Los boletines 61 19 25 y 61 22 25 describen la CCU-03 de 7,4 u 11 kW con niveles de integración de 24-07-500 a 25-11-5xx. El taller comprueba la versión antes de proponer una actualización. El caso 0318E2 del boletín 61 23 25 corresponde a una unidad de 7,4 kW y un cargador externo de otra marca de 120 V Level 1 en EE. UU. No se puede extrapolar a otras redes.

¿Y si se interrumpió la entrega de energía?

Estos documentos no determinan la causa del corte. El coche puede intentar reanudar la carga automáticamente. Según BMW USA, la aplicación no permite forzar el reinicio de esa sesión interrumpida. Sigue las instrucciones del vehículo. Si se repite, pide al taller que coteje el registro de la estación con la memoria de la CCU antes de plantear su sustitución.

Si aparece 0318E2, fotografía la placa del cargador. En el caso descrito, el coche estaba limitado a 12 A y el cargador admitía 16 A. No modifiques la corriente para intentar reproducir el fallo.

Fuentes

BMW USA · 61 19 25 · rev. 2

BMW USA · 61 22 25 · rev. 1

BMW USA · 61 23 25 · rev. 1

My BMW USA · Charging history

My BMW USA · Charging interruption

My BMW USA · Missing data

---

- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11030053-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11030052-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11030051-0001.pdf>
- <https://faq.bmwusa.com/s/article/My-BMW-App-Charging-Charging-history-Information-on-charging-processes-Jp6TX>
- <https://faq.bmwusa.com/s/article/My-BMW-App-Charging-Restart-charging-process-after-charging-interruption-F7AHR>
- <https://faq.bmwusa.com/s/article/My-BMW-App-Charging-Charging-history-No-data-available-FR2dc>

## También te puede interesar

- [Tras la actualización de mi BMW M5 aparece un aviso de frenos. ¿Qué debe comprobar el taller?](bmw-m5-g90-brake-warning-after-update.md)
- [Mi M5 G90 da un tirón al aparcar en eléctrico. ¿Sirve la potencia del cargador de casa para comprobar el boletín?](../../library-306/es/bmw-m5-g90-electric-parking-jerk.md)
