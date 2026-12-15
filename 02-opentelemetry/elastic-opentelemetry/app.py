import os
import time
import random

from dotenv import load_dotenv

from opentelemetry import metrics
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import (
    PeriodicExportingMetricReader,
)
from opentelemetry.exporter.otlp.proto.http.metric_exporter import (
    OTLPMetricExporter,
)
from opentelemetry.sdk.resources import Resource


load_dotenv()

service_name = os.getenv(
    "OTEL_SERVICE_NAME",
    "sre-custom-metrics"
)

environment = os.getenv(
    "OTEL_ENVIRONMENT",
    "training"
)

endpoint = os.environ["ELASTIC_OTLP_ENDPOINT"].rstrip("/")

api_key = os.environ["ELASTIC_APM_API_KEY"]

if not api_key or api_key.startswith("REPLACE_"):
    raise ValueError("Configure ELASTIC_APM_API_KEY")


resource = Resource.create({
    "service.name": service_name,
    "deployment.environment.name": environment,
})


exporter = OTLPMetricExporter(
    endpoint=f"{endpoint}/v1/metrics",
    headers={
        "Authorization": f"ApiKey {api_key}"
    },
)


reader = PeriodicExportingMetricReader(
    exporter,
    export_interval_millis=10000,
)


provider = MeterProvider(
    resource=resource,
    metric_readers=[reader],
)

metrics.set_meter_provider(provider)

meter = metrics.get_meter("sre.training.metrics")


orders_counter = meter.create_counter(
    name="training.orders.total",
    description="Total processed orders",
    unit="1",
)

errors_counter = meter.create_counter(
    name="training.errors.total",
    description="Total application errors",
    unit="1",
)

response_time = meter.create_histogram(
    name="training.response.duration",
    description="Application response duration",
    unit="ms",
)

active_users = meter.create_up_down_counter(
    name="training.active_users",
    description="Current active users",
    unit="1",
)


print("Starting SRE Custom Metrics Training...")
print(f"Service: {service_name}")
print(f"Environment: {environment}")

current_active_users = 0

try:
    while True:

        region = random.choice([
            "mexico",
            "colombia",
            "costarica"
        ])

        duration = random.uniform(50, 800)

        error = random.random() < 0.10

        attributes = {
            "region": region,
            "application": "ecommerce",
        }

        orders_counter.add(
            1,
            attributes=attributes,
        )

        response_time.record(
            duration,
            attributes=attributes,
        )

        if error:
            errors_counter.add(
                1,
                attributes=attributes,
            )

        new_active_users = random.randint(10, 100)

        active_users.add(
            new_active_users - current_active_users,
            attributes={"application": "ecommerce"},
        )

        current_active_users = new_active_users

        print(
            f"Region={region} "
            f"Duration={duration:.2f}ms "
            f"Error={error} "
            f"ActiveUsers={current_active_users}"
        )

        time.sleep(2)

except KeyboardInterrupt:
    print("Stopping metrics generation...")

finally:
    provider.shutdown()
