from pydantic import BaseModel, Field, ConfigDict
from typing import Dict, Optional
from datetime import datetime, timezone
import uuid


class CookieConsent(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: Optional[str] = None  # Optional: for authenticated users
    session_id: Optional[str] = None  # Optional: for tracking
    preferences: Dict[str, bool]
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    ip_address: Optional[str] = None  # Optional: for compliance records
    user_agent: Optional[str] = None  # Optional: for tracking


class CookieConsentCreate(BaseModel):
    preferences: Dict[str, bool]
    user_id: Optional[str] = None
    session_id: Optional[str] = None
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
