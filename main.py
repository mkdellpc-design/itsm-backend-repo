import os
import psycopg2
from psycopg2.extras import RealDictCursor
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="ITSM Backend API")

DB_HOST = os.getenv("DB_HOST", "psql-itsm-dev.itsm.postgres.database.azure.com")
DB_NAME = os.getenv("DB_NAME", "itsm_db")
DB_USER = os.getenv("DB_USER", "psqladmin")
DB_PASS = os.getenv("DB_PASSWORD", "")

def get_db():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        sslmode="require",
    )

class Device(BaseModel):
    name: str
    asset_id: str
    assigned_to: str
    status: str = "Active"

@app.get("/api/health")
def health_check():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT 1;")
        cur.close()
        conn.close()
        return {"api": "Connected", "database": "Healthy"}
    except Exception:
        return {"api": "Connected", "database": "Unhealthy"}

@app.get("/api/devices")
def list_devices():
    conn = get_db()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id, name, asset_id, assigned_to, status FROM devices ORDER BY id DESC;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

@app.post("/api/devices")
def create_device(device: Device):
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO devices (name, asset_id, assigned_to, status) VALUES (%s, %s, %s, %s) RETURNING id;",
            (device.name, device.asset_id, device.assigned_to, device.status),
        )
        new_id = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()
        return {"id": new_id, **device.dict()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/devices/{device_id}")
def delete_device(device_id: int):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM devices WHERE id = %s;", (device_id,))
    conn.commit()
    cur.close()
    conn.close()
    return {"deleted": device_id}
