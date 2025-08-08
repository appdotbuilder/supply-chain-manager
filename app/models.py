from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
from decimal import Decimal
from enum import Enum


# Enum for facility types
class FacilityType(str, Enum):
    SUPPLIER = "supplier"
    PORT = "port"
    WAREHOUSE = "warehouse"
    HEADQUARTER = "headquarter"
    OFFICE = "office"
    DISTRIBUTOR = "distributor"


# Persistent model for facilities (stored in database)
class Facility(SQLModel, table=True):
    __tablename__ = "facilities"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    facility_id: str = Field(unique=True, max_length=100, description="Unique facility identifier")
    name: str = Field(max_length=255, description="Facility name")
    city: str = Field(max_length=100, description="City where facility is located")
    country: str = Field(max_length=100, description="Country where facility is located")
    latitude: Decimal = Field(decimal_places=6, max_digits=9, description="Latitude coordinate")
    longitude: Decimal = Field(decimal_places=6, max_digits=9, description="Longitude coordinate")
    facility_type: FacilityType = Field(description="Type of facility")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


# Non-persistent schemas for CRUD operations
class FacilityCreate(SQLModel, table=False):
    facility_id: str = Field(max_length=100, description="Unique facility identifier")
    name: str = Field(max_length=255, description="Facility name")
    city: str = Field(max_length=100, description="City where facility is located")
    country: str = Field(max_length=100, description="Country where facility is located")
    latitude: Decimal = Field(decimal_places=6, max_digits=9, description="Latitude coordinate")
    longitude: Decimal = Field(decimal_places=6, max_digits=9, description="Longitude coordinate")
    facility_type: FacilityType = Field(description="Type of facility")


class FacilityUpdate(SQLModel, table=False):
    facility_id: Optional[str] = Field(default=None, max_length=100, description="Unique facility identifier")
    name: Optional[str] = Field(default=None, max_length=255, description="Facility name")
    city: Optional[str] = Field(default=None, max_length=100, description="City where facility is located")
    country: Optional[str] = Field(default=None, max_length=100, description="Country where facility is located")
    latitude: Optional[Decimal] = Field(default=None, decimal_places=6, max_digits=9, description="Latitude coordinate")
    longitude: Optional[Decimal] = Field(
        default=None, decimal_places=6, max_digits=9, description="Longitude coordinate"
    )
    facility_type: Optional[FacilityType] = Field(default=None, description="Type of facility")


class FacilityResponse(SQLModel, table=False):
    id: int
    facility_id: str
    name: str
    city: str
    country: str
    latitude: Decimal
    longitude: Decimal
    facility_type: FacilityType
    created_at: str  # Will be serialized as ISO format string
    updated_at: str  # Will be serialized as ISO format string
