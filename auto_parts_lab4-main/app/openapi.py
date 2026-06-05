from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

from app.config import settings


PROTECTED_PATH_PREFIXES = (
    "/auth/whoami",
    "/auth/logout",
    "/auth/logout-all",
    "/api/v1/parts",
)


def install_custom_openapi(app: FastAPI) -> None:
    def custom_openapi():
        if app.openapi_schema:
            return app.openapi_schema

        schema = get_openapi(
            title=app.title,
            version=app.version,
            description=app.description,
            routes=app.routes,
        )

        components = schema.setdefault("components", {})
        security_schemes = components.setdefault("securitySchemes", {})
        security_schemes.update(
            {
                "AccessTokenCookie": {
                    "type": "apiKey",
                    "in": "cookie",
                    "name": "access_token",
                    "description": "JWT access token in HttpOnly cookie. It is set automatically after POST /auth/login.",
                },
                "RefreshTokenCookie": {
                    "type": "apiKey",
                    "in": "cookie",
                    "name": "refresh_token",
                    "description": "JWT refresh token in HttpOnly cookie. Used by POST /auth/refresh.",
                },
                "BearerAuth": {
                    "type": "http",
                    "scheme": "bearer",
                    "bearerFormat": "JWT",
                    "description": "Alternative JWT authorization header for manual Swagger UI testing.",
                },
                "YandexOAuth": {
                    "type": "oauth2",
                    "flows": {
                        "authorizationCode": {
                            "authorizationUrl": "https://oauth.yandex.ru/authorize",
                            "tokenUrl": "https://oauth.yandex.ru/token",
                            "scopes": {
                                "login:email": "Access to Yandex account email",
                                "login:info": "Access to basic Yandex profile",
                            },
                        }
                    },
                },
            }
        )

        paths = schema.get("paths", {})
        for path, methods in paths.items():
            for operation in methods.values():
                if not isinstance(operation, dict):
                    continue
                if path.startswith(PROTECTED_PATH_PREFIXES):
                    operation.setdefault("security", [{"AccessTokenCookie": []}, {"BearerAuth": []}])
                if path == "/auth/refresh":
                    operation.setdefault("security", [{"RefreshTokenCookie": []}])
                if path.startswith("/auth/oauth/"):
                    operation.setdefault("security", [{"YandexOAuth": []}])

        app.openapi_schema = schema
        return app.openapi_schema

    app.openapi = custom_openapi


def configure_docs(app: FastAPI) -> None:
    if not settings.is_docs_enabled:
        return

    install_custom_openapi(app)
