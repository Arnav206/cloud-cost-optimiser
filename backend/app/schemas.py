from pydantic import BaseModel, ConfigDict
from decimal import Decimal
from datetime import date


# BASE SCHEMA
class ORMResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# 1. PROVIDER RESPONSE


class ProviderResponse(ORMResponse):

    provider_id: int
    provider_name: str


# 2. REGION RESPONSE


class RegionResponse(ORMResponse):

    region_id: int
    provider_id: int
    region_name: str
    region_code: str


# 3. SERVICE RESPONSE


class ServiceResponse(ORMResponse):

    service_id: int
    provider_id: int
    service_name: str


# 4. RESOURCE TYPE RESPONSE


class ResourceTypeResponse(ORMResponse):

    resource_type_id: int
    service_id: int
    resource_name: str

    vcpu: int | None = None
    ram_gb: Decimal | None = None
    storage_gb: Decimal | None = None
    operating_system: str | None = None


# 5. PRICING RESPONSE


class PricingResponse(ORMResponse):

    pricing_id: int
    resource_type_id: int
    region_id: int

    pricing_model: str
    price: Decimal
    currency: str
    billing_unit: str

    effective_from: date | None = None
    effective_to: date | None = None

    source_url: str | None = None
    last_verified: date | None = None
