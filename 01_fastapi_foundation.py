from fastapi import FastAPI
from fastapi import Request
import uvicorn

app=FastAPI(title="Swiggy order service",
            description=("Internal API for managing orders." 
                         "Handle creation orderign and tracking "),
            version="1.2.1", docs_url="/docs", redoc_url="/redoc",
            openapi_url="/openapi.json"
            )

@app.get("/")
def read_roo():
    """Root End point - Health check"""
    return {"message":"Welcome to Swigguy",
            "status":"healthy"
            }
@app.get("/about")
def about():
    """Return API data"""
    return {
        "Service":"order-service",
        "status":"helthy",
        "team":"backend platform",
        "region":"tn-south-1"
    }

@app.get("/orders")
def list_orders():
    """List recent orders"""
    return {
       "orders": [
        {"id": 1, "item": "Butter Chicken", "status":"delivered" },
        {"id": 2, "item": "Masala Dosa", "status":"preparing"},
        {"id": 3, "item": "Paneer Tikka", "status":"delivered" }
        ]
        }

@app.get("/orders/status")
def order_status():
    """Get order status"""
    return {
    "total_today": "2_340_23",
    "top_city": "Bengaluru"
    }

@app. get ("/debug/request-info")
async def request_info(request: Request):
    """Inspect the raw request object"""
    return {
    "method" : request.method,
    "url": str(request.url),
    "headers": dict(request.headers),
    "path_params": request.path_params,
    "query_params": dict(request.query_params)
    }
 