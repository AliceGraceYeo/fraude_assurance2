from fastapi import APIRouter
from app.supabase_client import supabase

router = APIRouter()

@router.get("/")
def get_patients():

    response = supabase.table("patients").select("*").execute()

    return {
        "patients": response.data
    }