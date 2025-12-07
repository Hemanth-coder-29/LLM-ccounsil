"""Configuration for the LLM Council."""

import os
from dotenv import load_dotenv

load_dotenv()

# OpenRouter API key
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Council members - ALL FREE models
COUNCIL_MODELS = [
    "google/gemini-flash-1.5-8b",           # Free - Google's fast model
    "meta-llama/llama-3.1-8b-instruct:free", # Free - Meta's Llama 3.1
    "mistralai/mistral-7b-instruct:free",    # Free - Mistral AI
    "microsoft/phi-3-mini-128k-instruct:free", # Free - Microsoft Phi-3
]

# Chairman model - synthesizes final response
CHAIRMAN_MODEL = "mistralai/mistral-7b-instruct:free"  # Free

# OpenRouter API endpoint
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Data directory for conversation storage
DATA_DIR = "data/conversations"
