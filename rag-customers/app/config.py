import os
import logging
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

supabase = None
try:
    # Create supabase client only if both config values are provided
    if SUPABASE_URL and SUPABASE_KEY:
        from supabase import create_client, Client

        supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    else:
        logging.warning("Supabase URL/Key not provided. supabase client will be None.")
except Exception as e:
    logging.warning(f"Failed to create supabase client: {e}")
    supabase = None


def configure_openai():
    try:
        import openai

        if OPENAI_API_KEY:
            openai.api_key = OPENAI_API_KEY
        else:
            logging.warning("OPENAI_API_KEY not set; OpenAI client will not be configured.")
    except Exception as e:
        logging.warning(f"Failed to configure OpenAI client: {e}")