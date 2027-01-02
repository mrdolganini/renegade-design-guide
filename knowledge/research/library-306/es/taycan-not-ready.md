# Mi Taycan no se pone en marcha, ¿falló el cargador?

[Leer en RNG](https://rng-t.com/es/research/taycan-not-ready/)

¿La carga nunca llegó a empezar, terminó pero la batería de 12 V amaneció descargada o el coche no queda listo para circular? Guarda la hora de fin de la sesión y el mensaje del cuadro. Si no queda listo, llama a la asistencia en carretera y evita manipular el sistema de alta tensión.

Para el Taycan Y1A de los años modelo 2020–2021 en EE. UU., Porsche distingue dos casos. En 209/20, mantener la comunicación con el cargador podía aumentar el consumo de la batería de 12 V. En 215/20, un fallo del programa de arranque de la unidad de control de la batería de alta tensión (BMC) podía descargarla o impedir la marcha. Ninguno explica por sí solo que la carga no empiece.

¿Qué registros apuntan al BMC?

Pide al taller que busque en Gateway, dentro del informe VAL, las cuatro combinaciones, U112100 (FF0047, FF004A) y U011200 (FF0004, FF0071). Si falta alguna, Porsche descarta ese fallo concreto. Si están todas, corresponde comprobar por VIN las intervenciones previas y el procedimiento vigente para actualizar el BMC. En los coches del año modelo 2020 podía seguir apareciendo E870 tras actualizar el programa de arranque. La batería de 12 V se evalúa por separado.

Los dos códigos principales no bastan. Pide los datos entre paréntesis de cada registro.

Anota cuándo terminó la carga y cuándo dejó de estar el coche listo para circular. Si la sesión nunca llegó a empezar, indícalo expresamente.

Fuentes

Porsche 215/20

Porsche 209/20

- <https://static.nhtsa.gov/odi/tsbs/2021/MC-10186362-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2020/MC-10185117-0001.pdf>

## También te puede interesar

- [¿Por qué mi Taycan pasa solo a N o P al detenerse?](../../library-221/es/taycan-shifts-to-neutral-at-stop.md)
