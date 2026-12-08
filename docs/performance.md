

*# Pruebas de rendimiento con Apache JMeter*



*## 1. Objetivo*



*Evaluar el comportamiento de la API del sistema ante diferentes niveles de concurrencia, midiendo los tiempos de respuesta, el rendimiento y los errores durante la ejecución de solicitudes HTTP.*



*## 2. Herramientas utilizadas*



*- Apache JMeter 5.6.3.*

*- Java OpenJDK 21.*

*- API desarrollada con Flask.*

*- Base de datos SQLite utilizada para las pruebas locales.*



*## 3. Endpoints evaluados*



*Se probaron dos operaciones de la API:*



*| Operación | Método | Endpoint | Autenticación |*

*|---|---|---|---|*

*| Obtener token | POST | `/api/tokens` | Basic Auth |*

*| Listar usuarios | GET | `/api/users?page=1\&per\_page=10` | Bearer Token |*



*El token obtenido mediante la primera solicitud se utiliza en la segunda para autenticar el acceso al listado de usuarios.*



*## 4. Configuración de las pruebas*



*Se utilizó un Thread Group de JMeter con dos solicitudes HTTP por iteración.*



*Se realizaron cuatro escenarios de carga:*



*| Escenario | Usuarios virtuales | Ramp-up | Iteraciones | Solicitudes totales |*

*|---|---:|---:|---:|---:|*

*| 1 | 10 | 5 s | 5 | 100 |*

*| 2 | 25 | 10 s | 5 | 250 |*

*| 3 | 50 | 20 s | 5 | 500 |*

*| 4 | 100 | 30 s | 5 | 1000 |*



*Cada iteración ejecuta una solicitud POST para obtener el token y una solicitud GET para listar usuarios.*



*Se utilizaron las siguientes validaciones:*

*- Código de respuesta HTTP 200 para la obtención del token.*

*- Extracción del token mediante JSON Extractor.*

*- Validación de la respuesta del listado de usuarios mediante JSON Assertion.*



*## 5. Resultados obtenidos*



*Los resultados corresponden a la fila TOTAL del Aggregate Report de cada ejecución.*



*| Métrica | 10 usuarios | 25 usuarios | 50 usuarios | 100 usuarios |*

*|---|---:|---:|---:|---:|*

*| Solicitudes | 100 | 250 | 500 | 1000 |*

*| Tiempo promedio | 98 ms | 99 ms | 99 ms | 102 ms |*

*| Mediana | 36 ms | 135 ms | 52 ms | 60 ms |*

*| Percentil 90 | 193 ms | 188 ms | 189 ms | 193 ms |*

*| Percentil 95 | 195 ms | 201 ms | 197 ms | 199 ms |*

*| Percentil 99 | 200 ms | 231 ms | 205 ms | 209 ms |*

*| Tiempo mínimo | 17 ms | 17 ms | 17 ms | 17 ms |*

*| Tiempo máximo | 200 ms | 350 ms | 212 ms | 215 ms |*

*| Throughput | 18.56 req/s | 23.67 req/s | 24.39 req/s | 32.64 req/s |*

*| Porcentaje de errores | 0% | 0% | 0% | 0% |*



*## 6. Análisis de resultados*



*- Se completaron 1850 solicitudes en los cuatro escenarios.*

*- No se registraron errores en ninguna de las ejecuciones.*

*- El tiempo promedio se mantuvo entre 98 ms y 102 ms.*

*- El percentil 95 se mantuvo entre 195 ms y 201 ms.*

*- El throughput aumentó conforme se incrementó la cantidad de usuarios virtuales, alcanzando 32.64 solicitudes por segundo en el escenario de 100 usuarios.*

*- El mayor tiempo de respuesta registrado fue de 350 ms en el escenario de 25 usuarios.*



*## 7. Conclusiones*



*Las pruebas permitieron comprobar que la API respondió correctamente ante los niveles de concurrencia evaluados en el entorno local.*



*Los tiempos promedio y los percentiles 95 se mantuvieron relativamente estables, mientras que el throughput aumentó hasta alcanzar 32.64 solicitudes por segundo.*



*No se registraron errores en las 1850 solicitudes ejecutadas.*



*Estos resultados describen únicamente el comportamiento observado durante las pruebas locales y no representan una garantía de rendimiento en un entorno de producción.*



*## 8. Evidencias*



*Los archivos generados por Apache JMeter se encuentran en `reports/performance/`:*



*- `jmeter\_10\_users.csv`*

*- `jmeter\_25\_users.csv`*

*- `jmeter\_50\_users.csv`*

*- `jmeter\_100\_users.csv`*



*El plan de pruebas se encuentra en la raíz del proyecto:*



*- `jmeter\_api\_test.jmx`*



