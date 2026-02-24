"""
Reporter Agent FastAPI Server for Cloud Run
Generates portfolio analysis reports using OpenAI Agents SDK.
"""

import os
import sys
import logging
import json
from typing import Dict, Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))

# Import GCP database library
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database'))
from src.client import CloudSQLClient

from agent import create_agent, ReporterContext, run_reporter_agent

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(title="Reporter Agent", description="Portfolio Analysis Report Generation Service")

# Initialize database client (will use environment variables)
db_client = None


def get_db_client():
    """Get or create database client"""
    global db_client
    if db_client is None:
        db_client = CloudSQLClient()
    return db_client


class ReporterRequest(BaseModel):
    """Request model for report generation"""
    job_id: str
    portfolio_data: Dict[str, Any] = None
    user_data: Dict[str, Any] = None


class ReporterResponse(BaseModel):
    """Response model for report generation"""
    success: bool
    message: str
    final_output: str = None


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "service": "Reporter Agent",
        "status": "healthy",
        "version": "1.0.0"
    }


@app.get("/health")
async def health():
    """Detailed health check"""
    try:
        # Test database connection
        client = get_db_client()
        result = client.query("SELECT 1 as health_check")

        return {
            "status": "healthy",
            "database": "connected",
            "checks": {
                "db_query": "passed"
            }
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=503, detail=f"Service unhealthy: {str(e)}")


@app.post("/analyze", response_model=ReporterResponse)
async def analyze_portfolio(request: ReporterRequest):
    """
    Generate portfolio analysis report.

    Args:
        request: Job ID and optional portfolio/user data

    Returns:
        Report generation status and content
    """
    try:
        logger.info(f"Received request to analyze portfolio for job {request.job_id}")

        db = get_db_client()

        # Load portfolio data from database if not provided
        portfolio_data = request.portfolio_data
        if not portfolio_data:
            try:
                job = db.query("SELECT * FROM analysis_jobs WHERE id = :job_id", {"job_id": request.job_id})
                if not job:
                    raise HTTPException(status_code=404, detail=f"Job {request.job_id} not found")

                job = job[0]
                user_id = job["clerk_user_id"]

                # Load user accounts and positions
                accounts = db.query("SELECT * FROM accounts WHERE clerk_user_id = :user_id", {"user_id": user_id})

                portfolio_data = {
                    "user_id": user_id,
                    "job_id": request.job_id,
                    "accounts": []
                }

                for account in accounts:
                    positions = db.query(
                        "SELECT * FROM positions WHERE account_id = :account_id",
                        {"account_id": account["id"]}
                    )

                    account_data = {
                        "id": account["id"],
                        "name": account["account_name"],
                        "type": account.get("account_type", "investment"),
                        "cash_balance": float(account.get("cash_balance", 0)),
                        "positions": []
                    }

                    for position in positions:
                        instrument = db.query(
                            "SELECT * FROM instruments WHERE symbol = :symbol",
                            {"symbol": position["symbol"]}
                        )
                        if instrument:
                            account_data["positions"].append({
                                "symbol": position["symbol"],
                                "quantity": float(position["quantity"]),
                                "instrument": instrument[0]
                            })

                    portfolio_data["accounts"].append(account_data)

            except Exception as e:
                logger.error(f"Could not load portfolio from database: {e}")
                raise HTTPException(status_code=400, detail="No portfolio data provided")

        # Load user data from database if not provided
        user_data = request.user_data
        if not user_data:
            try:
                job = db.query("SELECT * FROM analysis_jobs WHERE id = :job_id", {"job_id": request.job_id})
                if job and job[0].get("clerk_user_id"):
                    user = db.query(
                        "SELECT * FROM users WHERE clerk_user_id = :user_id",
                        {"user_id": job[0]["clerk_user_id"]}
                    )
                    if user:
                        user = user[0]
                        user_data = {
                            "years_until_retirement": user.get("years_until_retirement", 30),
                            "target_retirement_income": float(user.get("target_retirement_income", 80000))
                        }
                    else:
                        user_data = {
                            "years_until_retirement": 30,
                            "target_retirement_income": 80000
                        }
            except Exception as e:
                logger.warning(f"Could not load user data: {e}. Using defaults.")
                user_data = {
                    "years_until_retirement": 30,
                    "target_retirement_income": 80000
                }

        # Run the agent
        result = await run_reporter_agent(request.job_id, portfolio_data, user_data, db)

        logger.info(f"Reporter completed for job {request.job_id}")

        return ReporterResponse(**result)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Report generation failed: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.on_event("startup")
async def startup_event():
    """Initialize services on startup"""
    logger.info("Starting Reporter Agent service...")
    logger.info(f"Vertex AI Project: {os.getenv('VERTEX_PROJECT', 'not set')}")
    logger.info(f"Vertex AI Location: {os.getenv('VERTEX_LOCATION', 'not set')}")
    logger.info(f"Model ID: {os.getenv('VERTEX_MODEL_ID', 'gemini-2.0-flash-exp')}")
    logger.info(f"Cloud SQL Instance: {os.getenv('CLOUD_SQL_INSTANCE', 'not set')}")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    global db_client
    if db_client:
        db_client.close()
    logger.info("Reporter Agent service stopped")


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "8080"))
    uvicorn.run(app, host="0.0.0.0", port=port)
