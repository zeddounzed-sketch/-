import base64
import binascii
import os

import modal
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, PlainTextResponse


APP_NAME = "clipmaster"
APP_PASSWORD_SECRET = "clipmaster"

image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("fastapi", "modal")
)

app = modal.App(APP_NAME)


def create_app() -> FastAPI:
    password = os.environ.get("APP_PASSWORD")
    web_app = FastAPI()

    @web_app.middleware("http")
    async def require_password(request: Request, call_next):
        if not password:
            return PlainTextResponse(
                "APP_PASSWORD is not configured", status_code=503
            )

        authorization = request.headers.get("Authorization", "")
        scheme, _, credentials = authorization.partition(" ")
        authenticated = False
        if scheme.lower() == "basic" and credentials:
            try:
                decoded = base64.b64decode(credentials, validate=True).decode("utf-8")
                _username, separator, supplied_password = decoded.partition(":")
                authenticated = (
                    separator == ":" and supplied_password == password
                )
            except (binascii.Error, UnicodeDecodeError):
                authenticated = False

        if not authenticated:
            return PlainTextResponse(
                "Authentication required",
                status_code=401,
                headers={"WWW-Authenticate": 'Basic realm="ClipMaster"'},
            )

        return await call_next(request)

    @web_app.get("/", response_class=HTMLResponse)
    async def index() -> HTMLResponse:
        return HTMLResponse(
            """
<!doctype html>
<html lang="en" dir="ltr">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>ClipMaster</title>
    <style>
      body {
        margin: 0;
        font-family: system-ui, -apple-system, sans-serif;
        background: #111827;
        color: #f9fafb;
      }
      main {
        max-width: 680px;
        margin: 0 auto;
        padding: 32px 20px;
      }
      h1 { margin-bottom: 8px; }
      p { color: #d1d5db; line-height: 1.5; }
    </style>
  </head>
  <body>
    <main>
      <h1>ClipMaster</h1>
      <p>Stage 1 is deployed and protected.</p>
    </main>
  </body>
</html>
"""
        )

    return web_app


@app.function(
    image=image,
    secrets=[modal.Secret.from_name(APP_PASSWORD_SECRET)],
)
@modal.asgi_app()
def web():
    return create_app()
