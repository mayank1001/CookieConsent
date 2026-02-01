from fastapi import FastAPI, APIRouter, Request
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List
import uuid
from datetime import datetime, timezone
from models import CookieConsent, CookieConsentCreate


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    model_config = ConfigDict(extra="ignore")  # Ignore MongoDB's _id field
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Hello World"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.model_dump()
    status_obj = StatusCheck(**status_dict)
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = status_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.status_checks.insert_one(doc)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    # Exclude MongoDB's _id field from the query results
    status_checks = await db.status_checks.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for check in status_checks:
        if isinstance(check['timestamp'], str):
            check['timestamp'] = datetime.fromisoformat(check['timestamp'])
    
    return status_checks


# Cookie Consent Endpoints
@api_router.post("/cookie-consent", response_model=CookieConsent)
async def save_cookie_consent(request: Request, input: CookieConsentCreate):
    """Save user's cookie consent preferences for GDPR/CCPA compliance"""
    consent_dict = input.model_dump()
    
    # Add IP and User-Agent if not provided
    if not consent_dict.get('ip_address'):
        consent_dict['ip_address'] = request.client.host if request.client else None
    if not consent_dict.get('user_agent'):
        consent_dict['user_agent'] = request.headers.get('user-agent')
    
    consent_obj = CookieConsent(**consent_dict)
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = consent_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.cookie_consents.insert_one(doc)
    return consent_obj


@api_router.get("/cookie-consent/stats")
async def get_cookie_consent_stats():
    """Get aggregated statistics about cookie consent choices"""
    total = await db.cookie_consents.count_documents({})
    
    analytics_accepted = await db.cookie_consents.count_documents(
        {"preferences.analytics": True}
    )
    marketing_accepted = await db.cookie_consents.count_documents(
        {"preferences.marketing": True}
    )
    
    return {
        "total_consents": total,
        "analytics_acceptance_rate": round((analytics_accepted / total * 100) if total > 0 else 0, 2),
        "marketing_acceptance_rate": round((marketing_accepted / total * 100) if total > 0 else 0, 2),
    }

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()