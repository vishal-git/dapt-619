# One place to create the LLM client, so the other scripts stay short.
#
# Put this line in a file called .env in the repo root (and never commit .env):
#   OPENAI_API_KEY=sk-...
# Other providers (Google Gemini, Mistral, ...) speak the same API: with the same `openai` library,
# you would pass base_url="<their address>" and their key.
import os
import sys

import certifi
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Some Windows setups point SSL_CERT_FILE at a certificate file that no longer exists, and then
# every call fails with "FileNotFoundError: No such file or directory". If that happens, we use
# the certificate file that comes with Python's certifi package instead.
if os.getenv("SSL_CERT_FILE") and not os.path.isfile(os.environ["SSL_CERT_FILE"]):
    os.environ["SSL_CERT_FILE"] = certifi.where()


def get_client() -> tuple[OpenAI, str]:
    """Return (client, model name), using the key in .env."""
    if os.getenv("OPENAI_API_KEY"):
        return OpenAI(api_key=os.getenv("OPENAI_API_KEY")), os.getenv("LLM_MODEL", "gpt-4.1-mini")
    if os.getenv("GITHUB_TOKEN"):
        sys.exit("GitHub Models was shut down on July 30, 2026, so GITHUB_TOKEN no longer works.\n"
                 "Add OPENAI_API_KEY=sk-... to .env instead (see class-material/llm-api.md).")
    sys.exit("No API key found. Add OPENAI_API_KEY=sk-... to a .env file in the repo root.")
