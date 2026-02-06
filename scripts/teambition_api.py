#!/usr/bin/env python3
"""Teambition Open Platform API helper.

Usage examples:
  python skills/teambition-api/scripts/teambition_api.py app-token
  python skills/teambition-api/scripts/teambition_api.py sso-url
  python skills/teambition-api/scripts/teambition_api.py user-access-token --code <AUTH_CODE>
  python skills/teambition-api/scripts/teambition_api.py user-info --user-access-token <USER_TOKEN>
  python skills/teambition-api/scripts/teambition_api.py query-projects
  python skills/teambition-api/scripts/teambition_api.py request --method GET --path /api/soa/project/query --auth
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request


def _default_config_path() -> str:
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    root_path = os.path.join(repo_root, "teambition.config.json")
    skill_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    skill_path = os.path.join(skill_root, "teambition.config.json")
    if os.path.exists(root_path):
        return root_path
    if os.path.exists(skill_path):
        return skill_path
    return skill_path


def _load_config() -> dict:
    path = os.getenv("TB_CONFIG_PATH") or _default_config_path()
    if not os.path.exists(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Invalid config JSON: {path}") from exc
    return data if isinstance(data, dict) else {}


CONFIG = _load_config()


def _config_value(key: str):
    value = CONFIG.get(key)
    return value


def _int_value(env_key: str, config_key: str, default: int) -> int:
    raw = os.getenv(env_key)
    if raw is None:
        raw = _config_value(config_key)
    if raw is None:
        return default
    try:
        return int(raw)
    except (TypeError, ValueError):
        return default


BASE_URL = os.getenv("TB_BASE_URL") or _config_value("baseUrl") or "https://open.teambition.com"
DEFAULT_TIMEOUT = _int_value("TB_TIMEOUT", "timeout", 20)


class ApiError(RuntimeError):
    def __init__(self, status: int | None, message: str) -> None:
        super().__init__(message)
        self.status = status


def _request(
    method: str,
    url: str,
    headers: dict | None = None,
    body: dict | None = None,
    timeout: int | None = None,
) -> dict:
    data = None
    req_headers = dict(headers or {})
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        req_headers.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout or DEFAULT_TIMEOUT) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        raise ApiError(exc.code, raw) from exc
    except urllib.error.URLError as exc:
        raise ApiError(None, str(exc)) from exc
    except json.JSONDecodeError as exc:
        raise ApiError(None, "invalid_json") from exc


def get_app_token(app_id: str, app_secret: str) -> dict:
    url = f"{BASE_URL}/api/appToken"
    return _request("POST", url, body={"appId": app_id, "appSecret": app_secret})


def build_sso_url(
    app_id: str,
    redirect_uri: str,
    state: str | None,
    response_type: str | None,
    scope: str | None,
) -> str:
    query = {
        "app_id": app_id,
        "redirect_uri": redirect_uri,
    }
    if state:
        query["state"] = state
    if response_type:
        query["response_type"] = response_type
    if scope:
        query["scope"] = scope
    return f"{BASE_URL}/api/oauth/sso?{urllib.parse.urlencode(query)}"


def get_user_access_token(
    app_access_token: str,
    code: str | None,
    grant_type: str,
    refresh_token: str | None,
    expires: int | None,
) -> dict:
    url = f"{BASE_URL}/api/oauth/userAccessToken"
    headers = {"Authorization": f"Bearer {app_access_token}"}
    body: dict[str, object] = {"grantType": grant_type}
    if expires is not None:
        body["expires"] = expires
    if grant_type == "authorization_code":
        if not code:
            raise ApiError(None, "code_required")
        body["code"] = code
    elif grant_type == "refresh_token":
        if not refresh_token:
            raise ApiError(None, "refreshToken_required")
        body["refreshToken"] = refresh_token
    else:
        raise ApiError(None, "unsupported_grantType")
    return _request("POST", url, headers=headers, body=body)


def get_user_info(app_access_token: str, user_access_token: str) -> dict:
    url = f"{BASE_URL}/api/oauth/userInfo"
    headers = {"Authorization": f"Bearer {app_access_token}"}
    body = {"userAccessToken": user_access_token}
    return _request("POST", url, headers=headers, body=body)


def query_projects(
    app_access_token: str,
    tenant_id: str,
    tenant_type: str,
    operator_id: str | None,
    project_ids: str | None,
    name: str | None,
    unique_id_prefix: str | None,
    page_size: int | None,
    page_token: str | None,
    source_id: str | None,
    visible: str | None,
    include_template: bool | None,
) -> dict:
    url = f"{BASE_URL}/api/soa/project/query"
    headers = {
        "Authorization": f"Bearer {app_access_token}",
        "X-Tenant-Id": tenant_id,
        "X-Tenant-Type": tenant_type,
    }
    if operator_id:
        headers["X-Operator-Id"] = operator_id
    query: dict[str, object] = {}
    if project_ids:
        query["projectIds"] = project_ids
    if name:
        query["name"] = name
    if unique_id_prefix:
        query["uniqueIdPrefix"] = unique_id_prefix
    if page_size is not None:
        query["pageSize"] = page_size
    if page_token:
        query["pageToken"] = page_token
    if source_id:
        query["sourceId"] = source_id
    if visible:
        query["visible"] = visible
    if include_template is not None:
        query["includeTemplate"] = "true" if include_template else "false"
    if query:
        url = f"{url}?{urllib.parse.urlencode(query)}"
    return _request("GET", url, headers=headers)


def _env_or_arg(value: str | None, env_key: str, config_key: str | None = None) -> str | None:
    if value:
        return value
    env_value = os.getenv(env_key) if env_key else None
    if env_value:
        return env_value
    if config_key:
        return _config_value(config_key)
    return None


def _print_json(data: dict) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=True))


def _require(value: str | None, name: str) -> str:
    if not value:
        raise ApiError(None, f"missing_{name}")
    return value


def _parse_kv(items: list[str]) -> dict[str, str]:
    result: dict[str, str] = {}
    for item in items:
        if "=" not in item:
            raise ApiError(None, f"invalid_kv:{item}")
        key, value = item.split("=", 1)
        key = key.strip()
        value = value.strip()
        if not key:
            raise ApiError(None, f"invalid_kv:{item}")
        if key in result:
            result[key] = f"{result[key]},{value}"
        else:
            result[key] = value
    return result


def _load_body(body_arg: str | None, body_file: str | None) -> dict | None:
    if body_file:
        with open(body_file, "r", encoding="utf-8") as handle:
            return json.load(handle)
    if not body_arg:
        return None
    if body_arg == "-":
        return json.loads(sys.stdin.read())
    if body_arg.startswith("@"):
        with open(body_arg[1:], "r", encoding="utf-8") as handle:
            return json.load(handle)
    return json.loads(body_arg)


def _build_url(base_url: str, path: str, query: dict[str, str]) -> str:
    base = base_url.rstrip("/")
    p = path if path.startswith("/") else f"/{path}"
    url = f"{base}{p}"
    if query:
        url = f"{url}?{urllib.parse.urlencode(query)}"
    return url


def main() -> int:
    parser = argparse.ArgumentParser(description="Teambition Open Platform API helper")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("app-token", help="Get app access token")

    sso_parser = subparsers.add_parser("sso-url", help="Build SSO URL")
    sso_parser.add_argument("--app-id")
    sso_parser.add_argument("--redirect-uri")
    sso_parser.add_argument("--state")
    sso_parser.add_argument("--response-type")
    sso_parser.add_argument("--scope")

    user_token_parser = subparsers.add_parser("user-access-token", help="Get user access token")
    user_token_parser.add_argument("--code")
    user_token_parser.add_argument("--grant-type", default="authorization_code")
    user_token_parser.add_argument("--refresh-token")
    user_token_parser.add_argument("--expires", type=int)

    user_info_parser = subparsers.add_parser("user-info", help="Get user info")
    user_info_parser.add_argument("--user-access-token")

    project_query_parser = subparsers.add_parser("query-projects", help="Query projects")
    project_query_parser.add_argument("--tenant-id")
    project_query_parser.add_argument("--tenant-type")
    project_query_parser.add_argument("--operator-id")
    project_query_parser.add_argument("--project-ids")
    project_query_parser.add_argument("--name")
    project_query_parser.add_argument("--unique-id-prefix")
    project_query_parser.add_argument("--page-size", type=int)
    project_query_parser.add_argument("--page-token")
    project_query_parser.add_argument("--source-id")
    project_query_parser.add_argument("--visible", choices=["project", "organization"])
    project_query_parser.add_argument("--include-template", action="store_true")
    project_query_parser.add_argument("--exclude-template", action="store_true")

    request_parser = subparsers.add_parser("request", help="Call arbitrary API")
    request_parser.add_argument("--method", required=True)
    request_parser.add_argument("--path", required=True)
    request_parser.add_argument("--base-url")
    request_parser.add_argument("--timeout", type=int)
    request_parser.add_argument("--header", action="append", default=[])
    request_parser.add_argument("--query", action="append", default=[])
    request_parser.add_argument("--body")
    request_parser.add_argument("--body-file")
    request_parser.add_argument("--bearer")
    request_parser.add_argument("--auth", action="store_true")
    request_parser.add_argument("--tenant-id")
    request_parser.add_argument("--tenant-type")
    request_parser.add_argument("--operator-id")

    args = parser.parse_args()

    try:
        if args.command == "app-token":
            app_id = _require(_env_or_arg(None, "TB_APP_ID", "appId"), "TB_APP_ID")
            app_secret = _require(_env_or_arg(None, "TB_APP_SECRET", "appSecret"), "TB_APP_SECRET")
            _print_json(get_app_token(app_id, app_secret))
            return 0

        if args.command == "sso-url":
            app_id = _require(_env_or_arg(args.app_id, "TB_APP_ID", "appId"), "TB_APP_ID")
            redirect_uri = _require(
                _env_or_arg(args.redirect_uri, "TB_REDIRECT_URI", "redirectUri"), "TB_REDIRECT_URI"
            )
            state = _env_or_arg(args.state, "TB_STATE", "state")
            print(build_sso_url(app_id, redirect_uri, state, args.response_type, args.scope))
            return 0

        if args.command == "user-access-token":
            app_access_token = _require(
                _env_or_arg(None, "TB_APP_ACCESS_TOKEN", "appAccessToken"), "TB_APP_ACCESS_TOKEN"
            )
            _print_json(
                get_user_access_token(
                    app_access_token,
                    args.code,
                    args.grant_type,
                    args.refresh_token,
                    args.expires,
                )
            )
            return 0

        if args.command == "user-info":
            app_access_token = _require(
                _env_or_arg(None, "TB_APP_ACCESS_TOKEN", "appAccessToken"), "TB_APP_ACCESS_TOKEN"
            )
            user_access_token = _require(
                _env_or_arg(args.user_access_token, "TB_USER_ACCESS_TOKEN", "userAccessToken"),
                "TB_USER_ACCESS_TOKEN",
            )
            _print_json(get_user_info(app_access_token, user_access_token))
            return 0

        if args.command == "query-projects":
            app_access_token = _require(
                _env_or_arg(None, "TB_APP_ACCESS_TOKEN", "appAccessToken"), "TB_APP_ACCESS_TOKEN"
            )
            tenant_id = _require(
                _env_or_arg(args.tenant_id, "TB_TENANT_ID", "tenantId"), "TB_TENANT_ID"
            )
            tenant_type = _env_or_arg(args.tenant_type, "TB_TENANT_TYPE", "tenantType") or "organization"
            operator_id = _env_or_arg(args.operator_id, "TB_OPERATOR_ID", "operatorId")
            include_template = None
            if args.include_template:
                include_template = True
            if args.exclude_template:
                include_template = False
            if args.include_template and args.exclude_template:
                raise ApiError(None, "include_exclude_conflict")
            _print_json(
                query_projects(
                    app_access_token,
                    tenant_id,
                    tenant_type,
                    operator_id,
                    args.project_ids,
                    args.name,
                    args.unique_id_prefix,
                    args.page_size,
                    args.page_token,
                    args.source_id,
                    args.visible,
                    include_template,
                )
            )
            return 0

        if args.command == "request":
            headers = _parse_kv(args.header)
            query = _parse_kv(args.query)
            if args.auth or args.bearer:
                token = args.bearer or _env_or_arg(None, "TB_APP_ACCESS_TOKEN", "appAccessToken")
                token = _require(token, "TB_APP_ACCESS_TOKEN")
                headers.setdefault("Authorization", f"Bearer {token}")
            tenant_id = _env_or_arg(args.tenant_id, "TB_TENANT_ID", "tenantId")
            tenant_type = _env_or_arg(args.tenant_type, "TB_TENANT_TYPE", "tenantType") or "organization"
            operator_id = _env_or_arg(args.operator_id, "TB_OPERATOR_ID", "operatorId")
            if tenant_id:
                headers.setdefault("X-Tenant-Id", tenant_id)
                headers.setdefault("X-Tenant-Type", tenant_type)
            if operator_id:
                headers.setdefault("X-Operator-Id", operator_id)
            body = _load_body(args.body, args.body_file)
            base_url = args.base_url or BASE_URL
            url = _build_url(base_url, args.path, query)
            _print_json(_request(args.method.upper(), url, headers=headers, body=body, timeout=args.timeout))
            return 0
    except ApiError as exc:
        payload = {"error": str(exc), "status": exc.status}
        print(json.dumps(payload, indent=2, ensure_ascii=True), file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
