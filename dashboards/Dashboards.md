# Dashboards de Grafana

Este directorio contiene los dashboards exportados del laboratorio SRE de Movie Store y capturas de referencia de su visualización.

Antes de importar un JSON, configura en Grafana la fuente de datos correspondiente. Los dashboards usan la variable `env` para cambiar entre ambientes como `dev` y `prod`.

## Capturas

| Captura | Dashboard exportado | Qué muestra |
| --- | --- | --- |
| [SRE Lab – Metrics](#sre-lab--metrics) | [`sre-lab-metrics.json`](./sre-lab-metrics.json) | Métricas operativas: solicitudes, errores HTTP 5xx, latencia p95, disponibilidad, CPU, uso del pool de base de datos y timeouts. |
| [SRE Lab – Business Metrics](#sre-lab--business-metrics) | [`sre-lab-business-metrics.json`](./sre-lab-business-metrics.json) | Indicadores de negocio: checkouts completados y perdidos, abandono de carritos, pagos intentados y rechazados, conversión y éxito de pagos. |

## SRE Lab – Metrics

![SRE Lab – Metrics](<./SRE Lab – Metrics.png>)

Este dashboard ofrece una visión técnica del servicio:

- **KPIs actuales:** tasa de solicitudes, porcentaje de 5xx, latencia p95, CPU y conexiones al pool.
- **Disponibilidad y cumplimiento de SLO:** disponibilidad del rango y porcentaje de solicitudes dentro del objetivo de latencia.
- **Tráfico y errores:** evolución de solicitudes, errores 5xx y latencia.
- **Recursos y base de datos:** CPU, uso del pool y timeouts.
- **Datos detallados:** tabla con las mediciones por minuto.

Es útil para observar el inicio de la degradación, comparar estados normales y incidentes, y verificar si una mitigación reduce la saturación y los errores.

## SRE Lab – Business Metrics

![SRE Lab – Business Metrics](<./SRE Lab – Business Metrics.png>)

Este dashboard relaciona el comportamiento técnico con los resultados del flujo de checkout:

- **KPIs de negocio:** checkouts completados, abandono de carritos, pagos rechazados y pagos declinados en el rango.
- **Embudo de checkout:** inicio y completación de checkouts.
- **Pagos:** intentos frente a pagos rechazados.
- **Porcentajes:** abandono de carrito, rechazo de pagos y conversión.
- **Datos detallados:** tabla con las métricas comerciales por minuto.

Es útil para evaluar el impacto de un incidente en las compras y comprobar si la recuperación técnica también se traduce en recuperación de conversión y pagos.

## Reglas de alerta

[`sre-lab-alert-rules.yaml`](./sre-lab-alert-rules.yaml) contiene las reglas de alerta asociadas al escenario. Deben importarse o adaptarse a la instancia de Grafana y revisarse junto con los umbrales del entorno.
