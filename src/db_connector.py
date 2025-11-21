import os
from supabase import create_client, Client
from dotenv import load_dotenv
import pandas as pd

load_dotenv()

class DBConnector:
    def __init__(self):
        url: str = os.environ.get("SB_URL")
        key: str = os.environ.get("SB_KEY")
        self.supabase: Client = create_client(url, key)

    def get_or_create_user_by_sub(self, sub: str):
    # Try to fetch the user first
        response = self.supabase.table("users").select("*").eq("google_id", sub).execute()
        if response.data:
            return response.data[0]
        else:
            # Create if not exists
            self.supabase.table("users").insert({"google_id": sub}).execute()
            # Fetch again to return the new user
            new_user = self.supabase.table("users").select("*").eq("google_id", sub).execute()
            return new_user.data[0]


    def add_history(self, user_id: str, start_time: str, end_time: str, phase: str, wellness: int, comments: str):
        """
        Adds a new row to the history table.
        """
        try:
            self.supabase.table("history").insert({
                "user_id": user_id,
                "start_time": start_time.isoformat() if start_time else None,
                "end_time": end_time.isoformat() if end_time else None,
                "phase": phase,
                "wellness": wellness,
                "comments": comments
            }).execute()
        except Exception as e:
            print(e)
            return False    
        # if success return True
        return True


    def get_history(self, user_id: str):
        response = self.supabase.table("history").select("*").eq("user_id", user_id).execute()
        df = pd.DataFrame(response.data)
        return df
    
        
