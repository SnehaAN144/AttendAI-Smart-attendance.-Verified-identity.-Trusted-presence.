"""Server-only Supabase access. Never set per-user headers on the shared client."""
import logging
import os
import re
import traceback
from functools import wraps

import httpx
import streamlit as st
from supabase import create_client


class ConfigurationError(Exception):
    pass


class EmptyResponse(Exception):
    pass


def setting(name):
    value = os.environ.get(name) or st.secrets.get(name)
    if not value:
        raise ConfigurationError(name)
    return value


@st.cache_resource(ttl=2700, show_spinner=False)
def backend():
    url = setting("SUPABASE_URL").rstrip("/")
    key = setting("SUPABASE_KEY")
    if not re.fullmatch(r"https://[a-z0-9-]+\.supabase\.co", url) or not key.startswith("sb_publishable_"):
        raise ConfigurationError()
    uid = setting("ATTENDAI_BACKEND_UID")
    client = create_client(url, key)
    result = client.auth.sign_in_with_password({
        "email": setting("ATTENDAI_BACKEND_EMAIL"),
        "password": setting("ATTENDAI_BACKEND_PASSWORD"),
    })
    if not result.session or str(result.user.id) != uid:
        raise ConfigurationError()
    return client


def actor(role, expected=None):
    state = st.session_state
    if not state.get("is_logged_in") or state.get("user_role") != role:
        raise PermissionError()
    identity = state.get(role + "_data", {}).get(role + "_id")
    if not identity or (expected is not None and identity != expected):
        raise PermissionError()
    return identity


def execute(query, role, expected=None, *, required=False):
    # The SDK builds a separate RequestConfig for every operation.
    headers = query.request.headers
    if role in ("teacher", "student"):
        headers["x-attend-id"] = str(actor(role, expected))
    elif role not in ("credentials", "recognition"):
        raise PermissionError()
    headers["x-attend-role"] = role
    rows = query.execute().data
    if rows is None or (required and not rows):
        raise EmptyResponse()
    return rows


def error_message(exc, *, teacher=False):
    # Never log exception text, source lines, locals, request bodies or responses.
    code = str(getattr(exc, "code", ""))
    safe_code = code if re.fullmatch(r"[0-9A-Z]{5}|PGRST[0-9]{3}", code) else "-"
    frames = traceback.extract_tb(exc.__traceback__)
    logging.getLogger("attendai").error(
        "%s [%s]\n%s", type(exc).__name__, safe_code,
        "\n".join(f"{f.filename}:{f.lineno} in {f.name}" for f in frames),
    )
    if code == "23505":
        return "Username already taken." if teacher else "This record already exists."
    if code == "42501" or isinstance(exc, PermissionError):
        return "Access denied. Check your login and the AttendAI database policies."
    if isinstance(exc, (ConfigurationError, FileNotFoundError)) or code in (
        "invalid_credentials", "email_not_confirmed", "PGRST301", "PGRST303"
    ):
        return "Server authentication failed. Check the Supabase project and backend account settings."
    if isinstance(exc, (httpx.RequestError, ConnectionError, TimeoutError)) or type(exc).__name__ == "AuthRetryableError":
        return "Cannot reach Supabase. Check the connection and try again."
    if isinstance(exc, EmptyResponse):
        return "The database did not confirm this operation. Check the record before retrying."
    if code in ("23502", "23503", "22001", "22P02"):
        return "The database rejected these details. Check the fields and linked records."
    return "Could not complete the operation. Ask the administrator to check the server log."


def guarded(func):
    """Also protect dialog fragment reruns, which run outside the main script."""
    @wraps(func)
    def wrapped(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as exc:
            st.error(error_message(exc))
    return wrapped
