# Mi Cybertruck no llegó al límite. ¿Cómo distingo una sesión interrumpida de otra que nunca empezó?

[RNG Research](https://rng-t.com/es/research/cybertruck-charge-limit-not-reached/?utm_source=github&utm_medium=referral&utm_campaign=research221)

¿La pantalla indicaba que entraba energía desde el cargador? Si mostraba potencia de carga y aumentaba la autonomía ganada durante la sesión antes de detenerse, la carga sí empezó. Que el porcentaje siga igual no basta para saberlo.

Qué significa el azul

Según el manual de EE. UU., el azul fijo indica que el cable está conectado pero el vehículo no está cargando. Revisa la programación. El azul intermitente indica comunicación previa a la transferencia de energía. Con Powershare, el verde intermitente también puede indicar que el vehículo suministra energía. Comprueba el sentido del flujo en pantalla.

Dos avisos que permiten distinguir los casos

Con CP_a053, el vehículo detecta el conector pero la estación no se comunica con él y la carga no puede empezar. Con CP_a046, la carga se interrumpió al perderse la comunicación con el equipo. El rojo indica una parada por un fallo. El color no identifica la pieza averiada.

Consulta el historial de Supercharger o pide al operador la hora de inicio, la de fin y la energía entregada, si constan. Guarda el aviso, el límite y el identificador de la estación. La hora de conexión del cable no demuestra que empezara la carga. No uses equipos dañados.

Que no tengas recibo no significa que la carga nunca empezara. Si la estación registra más de cero kWh entregados en esa sesión, hubo transferencia de energía. Si faltan los datos de la estación, anota la hora y el aviso de la pantalla.

Documentación de Tesla EE. UU.

Tesla · Charging Instructions · Charge Port Light

Tesla · Troubleshooting Alerts · CP_a053 / CP_a046

Tesla · Supercharging · Charging History

---

- <https://www.tesla.com/ownersmanual/cybertruck/en_us/GUID-06CC33AC-2D99-4E39-8E8A-B4248FA1FD9C.html>
- <https://www.tesla.com/ownersmanual/cybertruck/en_us/GUID-9A3F0F72-71F4-433D-B68B-0A472A9359DF.html>
- <https://www.tesla.com/support/charging/supercharging>

## También te puede interesar

- [¿Por qué mi Tesla acelera menos y tarda más en cargar?](tesla-reduced-acceleration-slow-charging.md)
- [En Off-Road Vitals de mi Cybertruck aparece una temperatura en amarillo o rojo. ¿Cómo sé si es la del motor o la de la batería?](cybertruck-off-road-vitals-temperature.md)
- [La pantalla del Cybertruck se reinició tras una actualización. ¿Cómo compruebo cuándo ocurrió?](cybertruck-display-restart-after-update.md)
