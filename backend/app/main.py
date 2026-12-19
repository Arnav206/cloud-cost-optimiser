from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app  import models, schemas


app = FastAPI(
    title="Intelligent Cloud Cost Optimisation Tool",
    description="Cloud cost comparison and optimisation API",
    version="1.0.0",
)


# ROOT ENDPOINT
@app.get("/")
def root():
    return {"message": "Cloud Cost Optimisation Tool API is running"}


# GET ALL CLOUD PROVIDERS
@app.get("/providers", response_model=list[schemas.ProviderResponse])
def get_providers(db: Session = Depends(get_db)):
    providers = db.query(models.Provider).all()
    return providers

# GET ALL REGIONS 
@app.get("/regions", response_model=list[schemas.RegionResponse])
def get_regions(db: Session = Depends(get_db)):
    regions = db.query(models.Region).all()
    return regions

# GET ALL SERVICES
@app.get("/services", response_model=list[schemas.ServiceResponse])
def get_services(db: Session = Depends(get_db)):
    services = db.query(models.Service).all()
    return services

# GET ALL RESOURCE TYPES
@app.get("/resource-types", response_model=list[schemas.ResourceTypeResponse])
def get_resource_types(db: Session = Depends(get_db)):
    resource_types = db.query(models.ResourceType).all()
    return resource_types

# GET ALL PRICING
@app.get("/pricing", response_model=list[schemas.PricingResponse])
def get_pricing(db: Session = Depends(get_db)):
    pricing = db.query(models.Pricing).all()
    return pricing

      