# One place to create the LLM client, so the other scripts stay short.
#
# Put ONE of these lines in a file called .env in the repo root (and never commit .env):
#   GITHUB_TOKEN=github_pat_...     free, rate-limited: GitHub Models (no credit card)
#   OPENAI_API_KEY=sk-...           paid: OpenAI directly
# Both speak the same API, so the same `openai` library works for either one.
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
    """Return (client, model name) for whichever key is in .env."""
    if os.getenv("GITHUB_TOKEN"):
        client = OpenAI(base_url="https://models.github.ai/inference", api_key=os.getenv("GITHUB_TOKEN"))
        return client, "openai/gpt-4.1-mini"
    if os.getenv("OPENAI_API_KEY"):
        return OpenAI(api_key=os.getenv("OPENAI_API_KEY")), "gpt-4.1-mini"
    sys.exit("No API key found. Add GITHUB_TOKEN=... (or OPENAI_API_KEY=...) to a .env file in the repo root.")
