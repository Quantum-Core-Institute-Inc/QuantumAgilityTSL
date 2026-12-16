# Initial PostgreSQL model sketches

These are design sketches for the production backends. Implementation will use Django models.

## Organization
```python
class Organization(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
```

## Asset
```python
class Asset(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    parent = models.ForeignKey("self", null=True, blank=True, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    metadata = models.JSONField(default=dict)
```

## Report
```python
class Report(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    asset = models.ForeignKey(Asset, null=True, on_delete=models.SET_NULL)
    schema = models.CharField(max_length=64)
    payload = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
```

## FleetSnapshot / FleetAlert
```python
class FleetSnapshot(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    endpoint_id = models.CharField(max_length=255)
    inventory = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

class FleetAlert(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    endpoint_id = models.CharField(max_length=255)
    changes = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
```

## AuditEvent
```python
class AuditEvent(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    actor = models.CharField(max_length=255)
    action = models.CharField(max_length=128)
    outcome = models.CharField(max_length=32)
    detail = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
```
