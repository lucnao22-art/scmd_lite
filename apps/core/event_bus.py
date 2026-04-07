# apps/core/event_bus.py
import json
from django.conf import settings
import redis

redis_client = redis.StrictRedis(host=settings.REDIS_HOST, port=6379, db=0)

def publish_event(event_name, payload):
    redis_client.publish(event_name, json.dumps(payload))

def publish_incident_created(incident, tenant_id):
    payload = {
        "tenant_id": tenant_id,
        "incident_id": incident.id,
        "severity": incident.severity,
    }
    publish_event("incident.created", payload)
