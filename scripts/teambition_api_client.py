# Auto-generated client. Config helpers included.
from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
import urllib.error


def _default_config_path():
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    root_path = os.path.join(repo_root, "teambition.config.json")
    skill_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    skill_path = os.path.join(skill_root, "teambition.config.json")
    if os.path.exists(root_path):
        return root_path
    if os.path.exists(skill_path):
        return skill_path
    return skill_path


def _load_config():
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


def _int_value(env_key, config_key, default):
    raw = os.getenv(env_key)
    if raw is None:
        raw = CONFIG.get(config_key)
    if raw is None:
        return default
    try:
        return int(raw)
    except (TypeError, ValueError):
        return default


BASE_URL = os.getenv('TB_BASE_URL') or CONFIG.get('baseUrl') or 'https://open.teambition.com'
DEFAULT_TIMEOUT = _int_value('TB_TIMEOUT', 'timeout', 20)

class ApiError(RuntimeError):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status

class TeambitionApiClient:
    def __init__(self, base_url=None, timeout=None, app_access_token=None, tenant_id=None, tenant_type=None, operator_id=None, default_headers=None):
        app_access_token = app_access_token or os.getenv("TB_APP_ACCESS_TOKEN") or CONFIG.get("appAccessToken")
        tenant_id = tenant_id or os.getenv("TB_TENANT_ID") or CONFIG.get("tenantId")
        tenant_type = tenant_type or os.getenv("TB_TENANT_TYPE") or CONFIG.get("tenantType")
        operator_id = operator_id or os.getenv("TB_OPERATOR_ID") or CONFIG.get("operatorId")

        self.base_url = base_url or BASE_URL
        self.timeout = timeout or DEFAULT_TIMEOUT
        self.default_headers = dict(default_headers or {})
        if app_access_token:
            self.default_headers.setdefault('Authorization', f'Bearer {app_access_token}')
        if tenant_id:
            self.default_headers.setdefault('X-Tenant-Id', tenant_id)
            self.default_headers.setdefault('X-Tenant-Type', tenant_type or 'organization')
        if operator_id:
            self.default_headers.setdefault('X-Operator-Id', operator_id)

    def _merge_dicts(self, base, override, extra):
        data = dict(base or {})
        if override:
            data.update({k: v for k, v in override.items() if v is not None})
        if extra:
            data.update({k: v for k, v in extra.items() if v is not None})
        return data

    def _merge_body(self, body, body_fields):
        if body is None:
            return body_fields
        if body_fields:
            merged = dict(body)
            merged.update(body_fields)
            return merged
        return body

    def _format_path(self, path, params):
        if not params:
            return path
        try:
            return path.format(**params)
        except KeyError as exc:
            raise ApiError(None, f'missing_path_param:{exc}')

    def _request(self, method, path, headers, query, body, timeout=None):
        url = self.base_url.rstrip('/') + (path if path.startswith('/') else '/' + path)
        if query:
            url = url + '?' + urllib.parse.urlencode(query, doseq=True)
        data = None
        if body is not None:
            data = json.dumps(body).encode('utf-8')
            headers = dict(headers or {})
            headers.setdefault('Content-Type', 'application/json')
        req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout or self.timeout) as resp:
                raw = resp.read().decode('utf-8', errors='replace')
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode('utf-8', errors='replace')
            raise ApiError(exc.code, raw)
        except urllib.error.URLError as exc:
            raise ApiError(None, str(exc))
    # 接口: 获取应用授权Token
    # Doc: https://open.teambition.com/docs/apis/6687ac14c35daba54d25e578
    # 模块: 应用授权 > 获取应用授权Token
    def get_app_access_token(self, *, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', 'appToken', merged_headers, merged_query, merged_body, timeout)

    # 接口: 请求身份验证
    # Doc: https://open.teambition.com/docs/apis/6321c6cd912d20d3b5a48785
    # 模块: 身份验证(免登) > 请求身份验证
    # Query 参数: app_id, required=True, type=string; redirect_uri, required=True, type=string; state, required=True, type=string; response_type, required=False, type=string; scope, required=False, type=string
    def get_ssotoken(self, *, app_id, redirect_uri, state, response_type=None, scope=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        query_params = {}
        if app_id is None:
            raise ApiError(None, 'missing_app_id')
        if app_id is not None:
            query_params['app_id'] = app_id
        if redirect_uri is None:
            raise ApiError(None, 'missing_redirect_uri')
        if redirect_uri is not None:
            query_params['redirect_uri'] = redirect_uri
        if state is None:
            raise ApiError(None, 'missing_state')
        if state is not None:
            query_params['state'] = state
        if response_type is not None:
            query_params['response_type'] = response_type
        if scope is not None:
            query_params['scope'] = scope
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/oauth/authorize', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取登录用户身份
    # Doc: https://open.teambition.com/docs/apis/6321c6cd912d20d3b5a487bd
    # 模块: 身份验证(免登) > 获取登录用户身份
    # 请求头: Authorization, required=True, type=string
    def get_user_access_token(self, *, authorization=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v1/oauth/token', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取登录用户信息
    # Doc: https://open.teambition.com/docs/apis/6321c6cd912d20d3b5a487e2
    # 模块: 身份验证(免登) > 获取登录用户信息
    # 请求头: Authorization, required=True, type=string
    def get_oauth_user_info(self, *, authorization=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v1/oauth/users/info', merged_headers, merged_query, merged_body, timeout)

    # 接口: 批量查询用户应用可见性
    # Doc: https://open.teambition.com/docs/apis/6321c6cd912d20d3b5a4884b
    # 模块: 用户 > 批量查询用户应用可见性
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def check_user_visible_in_app(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v1/apps/users:exists', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询 IDMap
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a48e5f
    # 模块: 用户 > 查询 IDMap
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: tbId, required=False, type=string; refId, required=False, type=string; refer, required=True, type=string; extraUserId, required=False, type=string
    def query_id_maps(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, tb_id=None, ref_id=None, refer, extra_user_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if tb_id is not None:
            query_params['tbId'] = tb_id
        if ref_id is not None:
            query_params['refId'] = ref_id
        if refer is None:
            raise ApiError(None, 'missing_refer')
        if refer is not None:
            query_params['refer'] = refer
        if extra_user_id is not None:
            query_params['extraUserId'] = extra_user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/idmaps:query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 钉钉 userId 查询 Teambition userId
    # Doc: https://open.teambition.com/docs/apis/66792847912d20d3b5160f10
    # 模块: 用户 > 钉钉 userId 查询 Teambition userId
    # 请求头: Authorization, required=True, type=string; X-Tenant-type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Query 参数: dingUserIds, required=True, type=string
    def get_tb_user_id_by_ding_user_id(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, ding_user_ids, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        if ding_user_ids is None:
            raise ApiError(None, 'missing_ding_user_ids')
        if ding_user_ids is not None:
            query_params['dingUserIds'] = ding_user_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/idmap/dingtalk/getTbUserId', merged_headers, merged_query, merged_body, timeout)

    # 接口: Teambition userId 查询钉钉 userId
    # Doc: https://open.teambition.com/docs/apis/66792847912d20d3b5160f7d
    # 模块: 用户 > Teambition userId 查询钉钉 userId
    # 请求头: Authorization, required=True, type=string; X-Tenant-type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Query 参数: tbUserIds, required=True, type=string
    def get_ding_user_id_by_tb_user_id(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, tb_user_ids, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        if tb_user_ids is None:
            raise ApiError(None, 'missing_tb_user_ids')
        if tb_user_ids is not None:
            query_params['tbUserIds'] = tb_user_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/idmap/dingtalk/getDingUserId', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询企业绑定的钉钉 CorpId
    # Doc: https://open.teambition.com/docs/apis/66792847912d20d3b5161000
    # 模块: 用户 > 查询企业绑定的钉钉 CorpId
    # 请求头: Authorization, required=True, type=string; X-Tenant-type, required=True, type=string; X-Tenant-Id, required=True, type=string
    def get_ding_corp_id(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/idmap/dingtalk/getCorpId', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业信息
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a488f4
    # 模块: 企业 > 获取企业信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Path 参数: organizationId, required=True, type=string
    def get_org_info(self, *, organization_id, authorization=None, x_tenant_type=None, x_tenant_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询企业日历指定日期是否是工作日
    # Doc: https://open.teambition.com/docs/apis/693912aa92244c2db36b8ce7
    # 模块: 企业 > 查询企业日历指定日期是否是工作日
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: startDate, required=True, type=string; endDate, required=True, type=string
    def get_v3_calendar_workday(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, start_date, end_date, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if start_date is None:
            raise ApiError(None, 'missing_start_date')
        if start_date is not None:
            query_params['startDate'] = start_date
        if end_date is None:
            raise ApiError(None, 'missing_end_date')
        if end_date is not None:
            query_params['endDate'] = end_date
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/calendar/workday', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新企业日历
    # Doc: https://open.teambition.com/docs/apis/693912aa92244c2db36b8dba
    # 模块: 企业 > 更新企业日历
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def post_v3_calendar_workday_update(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/calendar/workday/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业的管理员（含拥有者）
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a48974
    # 模块: 通讯录 > 成员 > 获取企业的管理员（含拥有者）
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=False, type=string
    def list_org_admins(self, *, organization_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/admins', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业拥有者
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a489be
    # 模块: 通讯录 > 成员 > 获取企业拥有者
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Path 参数: organizationId, required=False, type=string
    def list_org_owners(self, *, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/owners', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业成员列表
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a489ee
    # 模块: 通讯录 > 成员 > 获取企业成员列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=False, type=string
    # Query 参数: pageToken, required=False, type=string; pageSize, required=False, type=integer; filter, required=False, type=string; roleId, required=False, type=string
    def list_org_members(self, *, organization_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, page_token=None, page_size=None, filter=None, role_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        if filter is not None:
            query_params['filter'] = filter
        if role_id is not None:
            query_params['roleId'] = role_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/members', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新企业成员
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a48a5b
    # 模块: 通讯录 > 成员 > 更新企业成员
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-ID, required=True, type=string
    # Path 参数: organizationId, required=False, type=string
    def update_org_member(self, *, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/oapi/organizations/{organizationId}/members:batchUpdate', merged_headers, merged_query, merged_body, timeout)

    # 接口: 启用企业成员账号
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a48a8e
    # 模块: 通讯录 > 成员 > 启用企业成员账号
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-ID, required=True, type=string
    # Path 参数: organizationId, required=False, type=string
    # Query 参数: _userId, required=False, type=string
    def enable_org_member(self, *, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, user_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        if user_id is not None:
            query_params['_userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/oapi/organizations/{organizationId}/members:enable', merged_headers, merged_query, merged_body, timeout)

    # 接口: 停用企业成员账号
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a48abe
    # 模块: 通讯录 > 成员 > 停用企业成员账号
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-ID, required=False, type=string
    # Path 参数: organizationId, required=False, type=string
    # Query 参数: _userId, required=True, type=string
    def disable_org_member(self, *, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, user_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        if user_id is None:
            raise ApiError(None, 'missing_user_id')
        if user_id is not None:
            query_params['_userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/oapi/organizations/{organizationId}/members:disable', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除企业成员
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a48afb
    # 模块: 通讯录 > 成员 > 删除企业成员
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-ID, required=True, type=string
    # Path 参数: organizationId, required=False, type=string
    # Query 参数: _userId, required=True, type=string
    def delete_org_member(self, *, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, user_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        if user_id is None:
            raise ApiError(None, 'missing_user_id')
        if user_id is not None:
            query_params['_userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/api/oapi/organizations/{organizationId}/members', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业成员数量
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a48b29
    # 模块: 通讯录 > 成员 > 获取企业成员数量
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Path 参数: organizationId, required=False, type=string
    # Query 参数: filter, required=False, type=string
    def count_org_members(self, *, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, filter=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        if filter is not None:
            query_params['filter'] = filter
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/members:getCount', merged_headers, merged_query, merged_body, timeout)

    # 接口: 批量获取企业成员
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a48b59
    # 模块: 通讯录 > 成员 > 批量获取企业成员
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Path 参数: organizationId, required=False, type=string
    def batch_get_org_members(self, *, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/oapi/organizations/{organizationId}/members:batchGet', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索企业成员
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a48b88
    # 模块: 通讯录 > 成员 > 搜索企业成员
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Path 参数: organizationId, required=False, type=string
    # Query 参数: query, required=True, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer; filter, required=False, type=string
    def search_org_members(self, *, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, query_2, page_token=None, page_size=None, filter=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        if query_2 is None:
            raise ApiError(None, 'missing_query_2')
        if query_2 is not None:
            query_params['query'] = query_2
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        if filter is not None:
            query_params['filter'] = filter
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/members:search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 离职企业成员账号
    # Doc: https://open.teambition.com/docs/apis/681b514d8657139bff2fe828
    # 模块: 通讯录 > 成员 > 离职企业成员账号
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=True, type=string
    # Path 参数: organizationId, required=False, type=string
    # Query 参数: _userId, required=False, type=string
    def resign_org_member(self, *, organization_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, user_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        if user_id is not None:
            query_params['_userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/oapi/organizations/{organizationId}/members:resignation', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业部门列表
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a48bbc
    # 模块: 通讯录 > 部门 > 获取企业部门列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Path 参数: organizationId, required=False, type=string
    # Query 参数: pageToken, required=False, type=string; pageSize, required=False, type=integer
    def list_departments(self, *, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/teams', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取子部门列表
    # Doc: https://open.teambition.com/docs/apis/667d5158912d20d3b5b75f43
    # 模块: 通讯录 > 部门 > 获取子部门列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Path 参数: organizationId, required=False, type=string; teamId, required=False, type=string
    # Query 参数: deptId, required=False, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer
    def list_sub_departments(self, *, organization_id=None, team_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, dept_id=None, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        if team_id is not None:
            path_params['teamId'] = team_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        if dept_id is not None:
            query_params['deptId'] = dept_id
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/teams/{teamId}/subTeams', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取部门成员列表
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a48bfc
    # 模块: 通讯录 > 部门 > 获取部门成员列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Path 参数: teamId, required=True, type=string; organizationId, required=False, type=string
    # Query 参数: deptId, required=True, type=string; omitSubDepartment, required=False, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer
    def list_department_members(self, *, team_id, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, dept_id, omit_sub_department=None, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if team_id is None:
            raise ApiError(None, 'missing_team_id')
        if team_id is not None:
            path_params['teamId'] = team_id
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        if dept_id is None:
            raise ApiError(None, 'missing_dept_id')
        if dept_id is not None:
            query_params['deptId'] = dept_id
        if omit_sub_department is not None:
            query_params['omitSubDepartment'] = omit_sub_department
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/teams/{teamId}/members', merged_headers, merged_query, merged_body, timeout)

    # 接口: 添加部门成员
    # Doc: https://open.teambition.com/docs/apis/667d5158912d20d3b5b76029
    # 模块: 通讯录 > 部门 > 添加部门成员
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: teamId, required=True, type=string; organizationId, required=False, type=string
    def add_department_members(self, *, team_id, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if team_id is None:
            raise ApiError(None, 'missing_team_id')
        if team_id is not None:
            path_params['teamId'] = team_id
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/oapi/organizations/{organizationId}/teams/{teamId}/members:batchAdd', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除部门成员
    # Doc: https://open.teambition.com/docs/apis/667d5159912d20d3b5b76087
    # 模块: 通讯录 > 部门 > 删除部门成员
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-ID, required=True, type=string
    # Path 参数: teamId, required=True, type=string; organizationId, required=False, type=string
    def remove_department_members(self, *, team_id, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if team_id is None:
            raise ApiError(None, 'missing_team_id')
        if team_id is not None:
            path_params['teamId'] = team_id
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/api/oapi/organizations/{organizationId}/teams/{teamId}/members:batchDelete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取用户加入的企业部门列表
    # Doc: https://open.teambition.com/docs/apis/6321c6ce912d20d3b5a48c30
    # 模块: 通讯录 > 部门 > 获取用户加入的企业部门列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Path 参数: userId, required=True, type=string
    # Query 参数: orgId, required=False, type=string; userId, required=True, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer
    def list_user_departments(self, *, user_id, authorization=None, x_tenant_type=None, x_tenant_id=None, org_id=None, user_id_2, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if user_id is None:
            raise ApiError(None, 'missing_user_id')
        if user_id is not None:
            path_params['userId'] = user_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        if org_id is not None:
            query_params['orgId'] = org_id
        if user_id_2 is None:
            raise ApiError(None, 'missing_user_id_2')
        if user_id_2 is not None:
            query_params['userId'] = user_id_2
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/users/{userId}/teams', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取部门详情
    # Doc: https://open.teambition.com/docs/apis/632828c3912d20d3b5aca571
    # 模块: 通讯录 > 部门 > 获取部门详情
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Path 参数: organizationId, required=False, type=string; teamId, required=False, type=string
    # Query 参数: deptId, required=False, type=string
    def get_department(self, *, organization_id=None, team_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, dept_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        if team_id is not None:
            path_params['teamId'] = team_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        if dept_id is not None:
            query_params['deptId'] = dept_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/teams/{teamId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建部门
    # Doc: https://open.teambition.com/docs/apis/632828c3912d20d3b5aca5ab
    # 模块: 通讯录 > 部门 > 创建部门
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: organizationId, required=False, type=string
    def create_department(self, *, organization_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/oapi/organizations/{organizationId}/teams', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新部门信息
    # Doc: https://open.teambition.com/docs/apis/632828c3912d20d3b5aca5ed
    # 模块: 通讯录 > 部门 > 更新部门信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: organizationId, required=False, type=string; teamId, required=False, type=string
    def update_department(self, *, organization_id=None, team_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        if team_id is not None:
            path_params['teamId'] = team_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/oapi/organizations/{organizationId}/teams/{teamId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除部门
    # Doc: https://open.teambition.com/docs/apis/632828c3912d20d3b5aca62a
    # 模块: 通讯录 > 部门 > 删除部门
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: organizationId, required=False, type=string; teamId, required=False, type=string
    def delete_department(self, *, organization_id=None, team_id=None, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        if team_id is not None:
            path_params['teamId'] = team_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/api/oapi/organizations/{organizationId}/teams/{teamId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 根据钉钉部门ID查询Teambition部门ID
    # Doc: https://open.teambition.com/docs/apis/6891b4441f7feac85b0b4314
    # 模块: 通讯录 > 部门 > 根据钉钉部门ID查询Teambition部门ID
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=True, type=string
    # Query 参数: dingTeamId, required=True, type=string
    def get_team_id_by_ding_team_id(self, *, organization_id, authorization=None, x_tenant_id=None, x_tenant_type=None, ding_team_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if ding_team_id is None:
            raise ApiError(None, 'missing_ding_team_id')
        if ding_team_id is not None:
            query_params['dingTeamId'] = ding_team_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/teams/getTeamIdByDingTeamId', merged_headers, merged_query, merged_body, timeout)

    # 接口: 根据Teambition部门ID查询钉钉部门ID
    # Doc: https://open.teambition.com/docs/apis/6891b70b1f7feac85b0b45da
    # 模块: 通讯录 > 部门 > 根据Teambition部门ID查询钉钉部门ID
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=True, type=string
    # Query 参数: teamId, required=True, type=string
    def get_ding_team_id_by_team_id(self, *, organization_id, authorization=None, x_tenant_id=None, x_tenant_type=None, team_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if team_id is None:
            raise ApiError(None, 'missing_team_id')
        if team_id is not None:
            query_params['teamId'] = team_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/teams/getDingTeamIdByTeamId', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取角色详情
    # Doc: https://open.teambition.com/docs/apis/64d34c89912d20d3b54f029c
    # 模块: 通讯录 > 角色 > 获取角色详情
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=True, type=string; pathRoleId, required=True, type=string
    # Query 参数: roleId, required=True, type=string
    def get_role_info(self, *, organization_id, path_role_id, authorization=None, x_tenant_id=None, x_tenant_type=None, role_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        if path_role_id is None:
            raise ApiError(None, 'missing_path_role_id')
        if path_role_id is not None:
            path_params['pathRoleId'] = path_role_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if role_id is None:
            raise ApiError(None, 'missing_role_id')
        if role_id is not None:
            query_params['roleId'] = role_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/roles/{pathRoleId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业角色列表
    # Doc: https://open.teambition.com/docs/apis/64d34c89912d20d3b54f0373
    # 模块: 通讯录 > 角色 > 获取企业角色列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=True, type=string
    # Query 参数: type, required=True, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer
    def list_org_roles(self, *, organization_id, authorization=None, x_tenant_id=None, x_tenant_type=None, type, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if type is None:
            raise ApiError(None, 'missing_type')
        if type is not None:
            query_params['type'] = type
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/roles', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建企业角色
    # Doc: https://open.teambition.com/docs/apis/67d275d8713c85f499e9437c
    # 模块: 通讯录 > 角色 > 创建企业角色
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=True, type=string
    def create_org_role(self, *, organization_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/oapi/organizations/{organizationId}/roles', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除部门
    # Doc: https://open.teambition.com/docs/apis/6925b08492244c2db3f9be56
    # 模块: 通讯录-v3 > 部门 > 删除部门
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: teamId, required=True, type=string
    def post_v3_team_remove(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, team_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if team_id is None:
            raise ApiError(None, 'missing_team_id')
        if team_id is not None:
            query_params['teamId'] = team_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-team/remove', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业部门
    # Doc: https://open.teambition.com/docs/apis/6925b08592244c2db3f9c3b3
    # 模块: 通讯录-v3 > 部门 > 获取企业部门
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: teamIds, required=False, type=string; parentId, required=False, type=string; returnSubTeams, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def get_v3_team_query(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, team_ids=None, parent_id=None, return_sub_teams=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if team_ids is not None:
            query_params['teamIds'] = team_ids
        if parent_id is not None:
            query_params['parentId'] = parent_id
        if return_sub_teams is not None:
            query_params['returnSubTeams'] = return_sub_teams
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/v3/soa-team/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 移动部门
    # Doc: https://open.teambition.com/docs/apis/6925b08592244c2db3f9c7ae
    # 模块: 通讯录-v3 > 部门 > 移动部门
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: teamId, required=True, type=string; parentId, required=False, type=string
    def post_v3_team_parent_update(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, team_id, parent_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if team_id is None:
            raise ApiError(None, 'missing_team_id')
        if team_id is not None:
            query_params['teamId'] = team_id
        if parent_id is not None:
            query_params['parentId'] = parent_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-team/parent/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新部门名称
    # Doc: https://open.teambition.com/docs/apis/6925b08592244c2db3f9c8b7
    # 模块: 通讯录-v3 > 部门 > 更新部门名称
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: teamId, required=True, type=string
    def post_v3_team_name_update(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, team_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if team_id is None:
            raise ApiError(None, 'missing_team_id')
        if team_id is not None:
            query_params['teamId'] = team_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-team/name/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取部门成员列表
    # Doc: https://open.teambition.com/docs/apis/6925b08592244c2db3f9c95d
    # 模块: 通讯录-v3 > 部门 > 获取部门成员列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: teamId, required=False, type=string; includeSubTeams, required=False, type=string; pageSize, required=False, type=string; pageToken, required=False, type=string
    def get_v3_team_member_query(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, team_id=None, include_sub_teams=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if team_id is not None:
            query_params['teamId'] = team_id
        if include_sub_teams is not None:
            query_params['includeSubTeams'] = include_sub_teams
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/v3/soa-team/member/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取部门成员数量
    # Doc: https://open.teambition.com/docs/apis/6925b08592244c2db3f9ca17
    # 模块: 通讯录-v3 > 部门 > 获取部门成员数量
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: teamId, required=False, type=string; includeSubTeams, required=False, type=string
    def get_v3_team_member_count(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, team_id=None, include_sub_teams=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if team_id is not None:
            query_params['teamId'] = team_id
        if include_sub_teams is not None:
            query_params['includeSubTeams'] = include_sub_teams
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/v3/soa-team/member/count', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新部门主管
    # Doc: https://open.teambition.com/docs/apis/6925b08592244c2db3f9cae6
    # 模块: 通讯录-v3 > 部门 > 更新部门主管
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: teamId, required=True, type=string
    def post_v3_team_leader_update(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, team_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if team_id is None:
            raise ApiError(None, 'missing_team_id')
        if team_id is not None:
            query_params['teamId'] = team_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-team/leader/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建部门
    # Doc: https://open.teambition.com/docs/apis/6925b08592244c2db3f9cbca
    # 模块: 通讯录-v3 > 部门 > 创建部门
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: parentId, required=False, type=string
    def post_v3_team_create(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, parent_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if parent_id is not None:
            query_params['parentId'] = parent_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-team/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除企业角色
    # Doc: https://open.teambition.com/docs/apis/6925b08592244c2db3f9ccca
    # 模块: 通讯录-v3 > 角色 > 删除企业角色
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: roleId, required=True, type=string
    def post_v3_role_remove(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, role_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if role_id is None:
            raise ApiError(None, 'missing_role_id')
        if role_id is not None:
            query_params['roleId'] = role_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-role/remove', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业角色
    # Doc: https://open.teambition.com/docs/apis/6925b08692244c2db3f9cdda
    # 模块: 通讯录-v3 > 角色 > 获取企业角色
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: roleIds, required=False, type=string; q, required=False, type=string; roleLevels, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def get_v3_role_query(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, role_ids=None, q=None, role_levels=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if role_ids is not None:
            query_params['roleIds'] = role_ids
        if q is not None:
            query_params['q'] = q
        if role_levels is not None:
            query_params['roleLevels'] = role_levels
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/v3/soa-role/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新企业角色权限
    # Doc: https://open.teambition.com/docs/apis/6925b08692244c2db3f9cebc
    # 模块: 通讯录-v3 > 角色 > 更新企业角色权限
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: roleId, required=True, type=string
    def post_v3_role_permission_update(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, role_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if role_id is None:
            raise ApiError(None, 'missing_role_id')
        if role_id is not None:
            query_params['roleId'] = role_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-role/permission/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新企业角色名称
    # Doc: https://open.teambition.com/docs/apis/6925b08692244c2db3f9cf63
    # 模块: 通讯录-v3 > 角色 > 更新企业角色名称
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: roleId, required=True, type=string
    def post_v3_role_name_update(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, role_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if role_id is None:
            raise ApiError(None, 'missing_role_id')
        if role_id is not None:
            query_params['roleId'] = role_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-role/name/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建企业角色
    # Doc: https://open.teambition.com/docs/apis/6925b08692244c2db3f9d037
    # 模块: 通讯录-v3 > 角色 > 创建企业角色
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def post_v3_role_create(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-role/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新成员信息
    # Doc: https://open.teambition.com/docs/apis/6925b08692244c2db3f9d130
    # 模块: 通讯录-v3 > 成员 > 更新成员信息
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: userId, required=False, type=string
    def post_v3_member_update(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, user_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_id is not None:
            query_params['userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-member/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新成员部门
    # Doc: https://open.teambition.com/docs/apis/6925b08692244c2db3f9d204
    # 模块: 通讯录-v3 > 成员 > 更新成员部门
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: userId, required=False, type=string
    def post_v3_member_team_update(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, user_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_id is not None:
            query_params['userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-member/team/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新成员角色
    # Doc: https://open.teambition.com/docs/apis/6925b08692244c2db3f9d2a8
    # 模块: 通讯录-v3 > 成员 > 更新成员角色
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: userId, required=False, type=string
    def post_v3_member_role_update(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, user_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_id is not None:
            query_params['userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-member/role/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除企业成员
    # Doc: https://open.teambition.com/docs/apis/6925b08692244c2db3f9d380
    # 模块: 通讯录-v3 > 成员 > 删除企业成员
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: userId, required=False, type=string
    def post_v3_member_role_remove(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, user_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_id is not None:
            query_params['userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-member/remove', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新成员标签
    # Doc: https://open.teambition.com/docs/apis/6925b08692244c2db3f9d4f9
    # 模块: 通讯录-v3 > 成员 > 更新成员标签
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: userId, required=False, type=string
    def post_v3_member_label_update(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, user_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_id is not None:
            query_params['userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-member/label/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 启用/停用成员
    # Doc: https://open.teambition.com/docs/apis/6925b08692244c2db3f9d59a
    # 模块: 通讯录-v3 > 成员 > 启用/停用成员
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: userId, required=False, type=string; enable, required=False, type=boolean
    def post_v3_member_enable_update(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, user_id=None, enable=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_id is not None:
            query_params['userId'] = user_id
        if enable is not None:
            query_params['enable'] = enable
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/v3/soa-member/enable/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业成员计数
    # Doc: https://open.teambition.com/docs/apis/6925b08692244c2db3f9d642
    # 模块: 通讯录-v3 > 成员 > 获取企业成员计数
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: userIds, required=False, type=string; q, required=False, type=string; employeeNumbers, required=False, type=string; phoneNumbers, required=False, type=string; emails, required=False, type=string; isDisable, required=False, type=string; roleIds, required=False, type=string; roleLevels, required=False, type=string
    def get_v3_member_count(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, user_ids=None, q=None, employee_numbers=None, phone_numbers=None, emails=None, is_disable=None, role_ids=None, role_levels=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_ids is not None:
            query_params['userIds'] = user_ids
        if q is not None:
            query_params['q'] = q
        if employee_numbers is not None:
            query_params['employeeNumbers'] = employee_numbers
        if phone_numbers is not None:
            query_params['phoneNumbers'] = phone_numbers
        if emails is not None:
            query_params['emails'] = emails
        if is_disable is not None:
            query_params['isDisable'] = is_disable
        if role_ids is not None:
            query_params['roleIds'] = role_ids
        if role_levels is not None:
            query_params['roleLevels'] = role_levels
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/v3/soa-member/count', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索群组
    # Doc: https://open.teambition.com/docs/apis/64d34c9c912d20d3b54f3379
    # 模块: 群组 > 群组管理 > 搜索群组
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=True, type=string
    # Query 参数: userId, required=False, type=string; query, required=True, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer
    def search_groups(self, *, organization_id, authorization=None, x_tenant_id=None, x_tenant_type=None, user_id=None, query_2, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_id is not None:
            query_params['userId'] = user_id
        if query_2 is None:
            raise ApiError(None, 'missing_query_2')
        if query_2 is not None:
            query_params['query'] = query_2
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/groups:search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建群组
    # Doc: https://open.teambition.com/docs/apis/64d34c9c912d20d3b54f33ea
    # 模块: 群组 > 群组管理 > 创建群组
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: organizationId, required=True, type=string
    def create_group(self, *, organization_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/oapi/organizations/{organizationId}/groups', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新群组
    # Doc: https://open.teambition.com/docs/apis/64d34c9c912d20d3b54f3487
    # 模块: 群组 > 群组管理 > 更新群组
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: organizationId, required=True, type=string; groupId, required=True, type=string
    def update_group(self, *, organization_id, group_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        if group_id is None:
            raise ApiError(None, 'missing_group_id')
        if group_id is not None:
            path_params['groupId'] = group_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/oapi/organizations/{organizationId}/groups/{groupId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除群组
    # Doc: https://open.teambition.com/docs/apis/64d34c9c912d20d3b54f34ee
    # 模块: 群组 > 群组管理 > 删除群组
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: organizationId, required=True, type=string; groupId, required=True, type=string
    def delete_group(self, *, organization_id, group_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        if group_id is None:
            raise ApiError(None, 'missing_group_id')
        if group_id is not None:
            path_params['groupId'] = group_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/api/oapi/organizations/{organizationId}/groups/{groupId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 批量获取群组信息
    # Doc: https://open.teambition.com/docs/apis/64d44dbe912d20d3b53a8340
    # 模块: 群组 > 群组管理 > 批量获取群组信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=True, type=string
    def batch_get_groups(self, *, organization_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/oapi/organizations/{organizationId}/groups:batchGet', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取群组成员列表
    # Doc: https://open.teambition.com/docs/apis/64d34cb2912d20d3b54f6d10
    # 模块: 群组 > 群组成员 > 获取群组成员列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=True, type=string; pathGroupId, required=True, type=string
    # Query 参数: groupId, required=True, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer
    def list_group_members(self, *, organization_id, path_group_id, authorization=None, x_tenant_id=None, x_tenant_type=None, group_id, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        if path_group_id is None:
            raise ApiError(None, 'missing_path_group_id')
        if path_group_id is not None:
            path_params['pathGroupId'] = path_group_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if group_id is None:
            raise ApiError(None, 'missing_group_id')
        if group_id is not None:
            query_params['groupId'] = group_id
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/oapi/organizations/{organizationId}/groups/{pathGroupId}/members', merged_headers, merged_query, merged_body, timeout)

    # 接口: 批量获取群组成员
    # Doc: https://open.teambition.com/docs/apis/64d34cb2912d20d3b54f6dba
    # 模块: 群组 > 群组成员 > 批量获取群组成员
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=True, type=string; groupId, required=True, type=string
    def batch_get_group_members(self, *, organization_id, group_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        if group_id is None:
            raise ApiError(None, 'missing_group_id')
        if group_id is not None:
            path_params['groupId'] = group_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/oapi/organizations/{organizationId}/groups/{groupId}/members:batchGet', merged_headers, merged_query, merged_body, timeout)

    # 接口: 添加群组成员
    # Doc: https://open.teambition.com/docs/apis/64d34cb2912d20d3b54f6e39
    # 模块: 群组 > 群组成员 > 添加群组成员
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=True, type=string; groupId, required=True, type=string
    def add_group_member(self, *, organization_id, group_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        if group_id is None:
            raise ApiError(None, 'missing_group_id')
        if group_id is not None:
            path_params['groupId'] = group_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/oapi/organizations/{organizationId}/groups/{groupId}/members', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除群组成员
    # Doc: https://open.teambition.com/docs/apis/64d34cb2912d20d3b54f6e8d
    # 模块: 群组 > 群组成员 > 删除群组成员
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=True, type=string; groupId, required=True, type=string
    # Query 参数: _userId, required=True, type=string
    def remove_group_member(self, *, organization_id, group_id, authorization=None, x_tenant_id=None, x_tenant_type=None, user_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        if group_id is None:
            raise ApiError(None, 'missing_group_id')
        if group_id is not None:
            path_params['groupId'] = group_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_id is None:
            raise ApiError(None, 'missing_user_id')
        if user_id is not None:
            query_params['_userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/api/oapi/organizations/{organizationId}/groups/{groupId}/members', merged_headers, merged_query, merged_body, timeout)

    # 接口: 归档任务(移入回收站)
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a43a
    # 模块: 任务 > 归档任务(移入回收站)
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def archive_task_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/archive', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务标题
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a4a0
    # 模块: 任务 > 更新任务标题
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_content_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/content', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除任务
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a5e1
    # 模块: 任务 > 删除任务
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def delete_task_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/task/{taskId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务截止时间
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a613
    # 模块: 任务 > 更新任务截止时间
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_due_date_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/dueDate', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务执行者
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a63d
    # 模块: 任务 > 更新任务执行者
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_executor_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/executor', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务参与者
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a66a
    # 模块: 任务 > 更新任务参与者
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_members_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/involveMembers', merged_headers, merged_query, merged_body, timeout)

    # 接口: 跨项目移动任务
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a69f
    # 模块: 任务 > 跨项目移动任务
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def move_task_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/move', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务开始时间
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a7ea
    # 模块: 任务 > 更新任务开始时间
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_start_date_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/startDate', merged_headers, merged_query, merged_body, timeout)

    # 接口: 改变任务的父任务
    # Doc: https://open.teambition.com/docs/apis/63a0818a912d20d3b56b9dea
    # 模块: 任务 > 改变任务的父任务
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_parent_v3(self, *, task_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/parent', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务StoryPoint
    # Doc: https://open.teambition.com/docs/apis/63a0818a912d20d3b56b9efc
    # 模块: 任务 > 更新任务StoryPoint
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_story_point_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/storyPoint', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务迭代
    # Doc: https://open.teambition.com/docs/apis/63ab255a912d20d3b596c750
    # 模块: 任务 > 更新任务迭代
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_sprint_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/sprint', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务的任务类型
    # Doc: https://open.teambition.com/docs/apis/64b0bc0f912d20d3b5178ce9
    # 模块: 任务 > 更新任务的任务类型
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_sfc_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/sfc', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务加锁/解锁动作
    # Doc: https://open.teambition.com/docs/apis/662213a0912d20d3b50bfd84
    # 模块: 任务 > 更新任务加锁/解锁动作
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_lock_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/task/{taskId}/access-policy/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务可见性
    # Doc: https://open.teambition.com/docs/apis/664c4d76912d20d3b50bde6e
    # 模块: 任务 > 更新任务可见性
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_visibility_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/task/{taskId}/visible/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务进度
    # Doc: https://open.teambition.com/docs/apis/63a0818a912d20d3b56b9d88
    # 模块: 任务 > 更新任务进度
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_progress_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/progress', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务列表
    # Doc: https://open.teambition.com/docs/apis/63a0818a912d20d3b56b9e50
    # 模块: 任务 > 更新任务列表
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_stage_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/stage/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 恢复任务(移出回收站)
    # Doc: https://open.teambition.com/docs/apis/66601201912d20d3b584bcc8
    # 模块: 任务 > 恢复任务(移出回收站)
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def restore_task_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/task/{taskId}/restore', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务状态
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a844
    # 模块: 任务 > 更新任务状态
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_status_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/taskflowstatus', merged_headers, merged_query, merged_body, timeout)

    # 接口: 评论任务
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a469
    # 模块: 任务 > 评论任务
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def create_task_comment_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/task/{taskId}/comment', merged_headers, merged_query, merged_body, timeout)

    # 接口: 通过TQL搜索自由任务和项目任务ID
    # Doc: https://open.teambition.com/docs/apis/64264d3e912d20d3b5883b0e
    # 模块: 任务 > 通过TQL搜索自由任务和项目任务ID
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=False, type=string
    # Query 参数: tql, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def search_tasks_by_tql(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, tql=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        if tql is not None:
            query_params['tql'] = tql
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/all-task/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务备注
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a6ca
    # 模块: 任务 > 更新任务备注
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_note_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/note', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务优先级
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a780
    # 模块: 任务 > 更新任务优先级
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_priority_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/priority', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务标签
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a819
    # 模块: 任务 > 更新任务标签
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_tags_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/tag', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a514
    # 模块: 任务 > 创建任务
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_task_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/task/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 任务富文本内容渲染为 html
    # Doc: https://open.teambition.com/docs/apis/65309201912d20d3b5cf2ab8
    # 模块: 任务 > 任务富文本内容渲染为 html
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: rtfFields, required=True, type=string; htmlExpireSeconds, required=False, type=integer
    def render_task_rtf_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, rtf_fields, html_expire_seconds=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if rtf_fields is None:
            raise ApiError(None, 'missing_rtf_fields')
        if rtf_fields is not None:
            query_params['rtfFields'] = rtf_fields
        if html_expire_seconds is not None:
            query_params['htmlExpireSeconds'] = html_expire_seconds
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/task/rtf/render', merged_headers, merged_query, merged_body, timeout)

    # 接口: 通过TQL搜索自由任务和项目任务ID (V2)
    # Doc: https://open.teambition.com/docs/apis/68672b12912d20d3b52442f2
    # 模块: 任务 > 通过TQL搜索自由任务和项目任务ID (V2)
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: tql, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def search_tasks_by_tqlv2(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, tql=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if tql is not None:
            query_params['tql'] = tql
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v2/all-task/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询任务详情
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a7b8
    # 模块: 任务 > 查询任务详情
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: taskId, required=False, type=string; shortIds, required=False, type=string; parentTaskId, required=False, type=string
    def query_task_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, task_id=None, short_ids=None, parent_task_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if task_id is not None:
            query_params['taskId'] = task_id
        if short_ids is not None:
            query_params['shortIds'] = short_ids
        if parent_task_id is not None:
            query_params['parentTaskId'] = parent_task_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/task/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取任务的表格自定义字段
    # Doc: https://open.teambition.com/docs/apis/682c19c9912d20d3b5a477bf
    # 模块: 任务 > 获取任务的表格自定义字段
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    # Query 参数: customfieldId, required=True, type=string
    def get_task_table_custom_field_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, customfield_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if customfield_id is None:
            raise ApiError(None, 'missing_customfield_id')
        if customfield_id is not None:
            query_params['customfieldId'] = customfield_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/task/{taskId}/customfield/table', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务的表格自定义字段
    # Doc: https://open.teambition.com/docs/apis/682c19c9912d20d3b5a47827
    # 模块: 任务 > 更新任务的表格自定义字段
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_table_custom_field_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/customfield/table/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目任务类型(提交项目ID), 创建企业任务类型
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49c04
    # 模块: 任务类型 > 创建项目任务类型(提交项目ID), 创建企业任务类型
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: projectId, required=False, type=string
    def create_sfc_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is not None:
            query_params['projectId'] = project_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/sfc/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目任务类型(提交项目ID), 删除企业任务类型
    # Doc: https://open.teambition.com/docs/apis/63a08188912d20d3b56b90bb
    # 模块: 任务类型 > 删除项目任务类型(提交项目ID), 删除企业任务类型
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: sfcId, required=True, type=string
    # Query 参数: projectId, required=False, type=string; archiveWhenImplemented, required=False, type=boolean
    def delete_sfc_v3(self, *, sfc_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id=None, archive_when_implemented=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if sfc_id is None:
            raise ApiError(None, 'missing_sfc_id')
        if sfc_id is not None:
            path_params['sfcId'] = sfc_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is not None:
            query_params['projectId'] = project_id
        if archive_when_implemented is not None:
            query_params['archiveWhenImplemented'] = archive_when_implemented
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/sfc/{sfcId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 修改项目下任务类型绑定工作流
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49cf7
    # 模块: 任务类型 > 修改项目下任务类型绑定工作流
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: sfcId, required=True, type=string
    # Query 参数: projectId, required=True, type=string
    def update_sfc_taskflow_v3(self, *, sfc_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if sfc_id is None:
            raise ApiError(None, 'missing_sfc_id')
        if sfc_id is not None:
            path_params['sfcId'] = sfc_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            query_params['projectId'] = project_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/sfc/{sfcId}/taskflow', merged_headers, merged_query, merged_body, timeout)

    # 接口: 修改项目任务类型(提交项目ID), 修改企业任务类型
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49c43
    # 模块: 任务类型 > 修改项目任务类型(提交项目ID), 修改企业任务类型
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: sfcId, required=True, type=string
    # Query 参数: projectId, required=False, type=string
    def update_sfc_v3(self, *, sfc_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if sfc_id is None:
            raise ApiError(None, 'missing_sfc_id')
        if sfc_id is not None:
            path_params['sfcId'] = sfc_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is not None:
            query_params['projectId'] = project_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/sfc/{sfcId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目/企业的任务类型的字段
    # Doc: https://open.teambition.com/docs/apis/63c7e586912d20d3b53ceb55
    # 模块: 任务类型 > 删除项目/企业的任务类型的字段
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: sfcId, required=True, type=string
    # Query 参数: projectId, required=False, type=string; fieldType, required=True, type=string; customfieldId, required=False, type=string
    def delete_sfc_field_v3(self, *, sfc_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id=None, field_type, customfield_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if sfc_id is None:
            raise ApiError(None, 'missing_sfc_id')
        if sfc_id is not None:
            path_params['sfcId'] = sfc_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is not None:
            query_params['projectId'] = project_id
        if field_type is None:
            raise ApiError(None, 'missing_field_type')
        if field_type is not None:
            query_params['fieldType'] = field_type
        if customfield_id is not None:
            query_params['customfieldId'] = customfield_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/sfc/{sfcId}/sf/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建/修改 项目/企业的任务类型的字段
    # Doc: https://open.teambition.com/docs/apis/63c7e586912d20d3b53cebc0
    # 模块: 任务类型 > 创建/修改 项目/企业的任务类型的字段
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: sfcId, required=True, type=string
    # Query 参数: projectId, required=False, type=string; fieldType, required=True, type=string; customfieldId, required=False, type=string
    def update_sfc_field_v3(self, *, sfc_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id=None, field_type, customfield_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if sfc_id is None:
            raise ApiError(None, 'missing_sfc_id')
        if sfc_id is not None:
            path_params['sfcId'] = sfc_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is not None:
            query_params['projectId'] = project_id
        if field_type is None:
            raise ApiError(None, 'missing_field_type')
        if field_type is not None:
            query_params['fieldType'] = field_type
        if customfield_id is not None:
            query_params['customfieldId'] = customfield_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/sfc/{sfcId}/sf', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索企业任务类型
    # Doc: https://open.teambition.com/docs/apis/63ee3ea2912d20d3b543f1ae
    # 模块: 任务类型 > 搜索企业任务类型
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: q, required=False, type=string; sfcIds, required=False, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer
    def search_org_sfc_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, q=None, sfc_ids=None, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if q is not None:
            query_params['q'] = q
        if sfc_ids is not None:
            query_params['sfcIds'] = sfc_ids
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/scenariofieldconfig/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目任务类型
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49cc4
    # 模块: 任务类型 > 获取项目任务类型
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: sfcIds, required=False, type=string; q, required=False, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer; objectTypes, required=False, type=string; sources, required=False, type=string
    def get_scenario_fields_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, sfc_ids=None, q=None, page_token=None, page_size=None, object_types=None, sources=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if sfc_ids is not None:
            query_params['sfcIds'] = sfc_ids
        if q is not None:
            query_params['q'] = q
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        if object_types is not None:
            query_params['objectTypes'] = object_types
        if sources is not None:
            query_params['sources'] = sources
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/scenariofieldconfig/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务列表
    # Doc: https://open.teambition.com/docs/apis/64264d40912d20d3b5884608
    # 模块: 任务列表 > 创建任务列表
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_task_stage_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/stage/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务列表名称
    # Doc: https://open.teambition.com/docs/apis/64264d43912d20d3b588580a
    # 模块: 任务列表 > 更新任务列表名称
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; stageId, required=True, type=string
    def update_task_stage_name_v3(self, *, project_id, stage_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if stage_id is None:
            raise ApiError(None, 'missing_stage_id')
        if stage_id is not None:
            path_params['stageId'] = stage_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/stage/{stageId}/name', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索任务列表
    # Doc: https://open.teambition.com/docs/apis/6363bcfb912d20d3b56fb13f
    # 模块: 任务列表 > 搜索任务列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: tasklistId, required=False, type=string; q, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string; stageIds, required=False, type=string
    def search_stages_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, tasklist_id=None, q=None, page_size=None, page_token=None, stage_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if tasklist_id is not None:
            query_params['tasklistId'] = tasklist_id
        if q is not None:
            query_params['q'] = q
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if stage_ids is not None:
            query_params['stageIds'] = stage_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/stage/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务分组
    # Doc: https://open.teambition.com/docs/apis/64264d40912d20d3b58848b3
    # 模块: 任务分组 > 创建任务分组
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_task_group_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/tasklist/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索任务分组
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a17d
    # 模块: 任务分组 > 搜索任务分组
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: q, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string; tasklistIds, required=False, type=string
    def search_task_groups_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, q=None, page_size=None, page_token=None, tasklist_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if q is not None:
            query_params['q'] = q
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if tasklist_ids is not None:
            query_params['tasklistIds'] = tasklist_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/tasklist/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务分组名称
    # Doc: https://open.teambition.com/docs/apis/64264d43912d20d3b588593e
    # 模块: 任务分组 > 更新任务分组名称
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; tasklistId, required=True, type=string
    def update_task_group_title_v3(self, *, project_id, tasklist_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if tasklist_id is None:
            raise ApiError(None, 'missing_tasklist_id')
        if tasklist_id is not None:
            path_params['tasklistId'] = tasklist_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/tasklist/{tasklistId}/title', merged_headers, merged_query, merged_body, timeout)

    # 接口: 完成迭代
    # Doc: https://open.teambition.com/docs/apis/63a08188912d20d3b56b9231
    # 模块: 迭代 > 完成迭代
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; sprintId, required=True, type=string
    def complete_sprint_v3(self, *, project_id, sprint_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if sprint_id is None:
            raise ApiError(None, 'missing_sprint_id')
        if sprint_id is not None:
            path_params['sprintId'] = sprint_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/sprint/{sprintId}/complete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建迭代
    # Doc: https://open.teambition.com/docs/apis/63a08188912d20d3b56b92b9
    # 模块: 迭代 > 创建迭代
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_sprint_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/sprint/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除迭代
    # Doc: https://open.teambition.com/docs/apis/63a08188912d20d3b56b9340
    # 模块: 迭代 > 删除迭代
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; sprintId, required=True, type=string
    def delete_sprint_v3(self, *, project_id, sprint_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if sprint_id is None:
            raise ApiError(None, 'missing_sprint_id')
        if sprint_id is not None:
            path_params['sprintId'] = sprint_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/sprint/{sprintId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 迭代标签更新
    # Doc: https://open.teambition.com/docs/apis/63a08188912d20d3b56b93a6
    # 模块: 迭代 > 迭代标签更新
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; sprintId, required=True, type=string
    def update_sprint_label_v3(self, *, project_id, sprint_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if sprint_id is None:
            raise ApiError(None, 'missing_sprint_id')
        if sprint_id is not None:
            path_params['sprintId'] = sprint_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/sprint/{sprintId}/label/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 迭代锁定
    # Doc: https://open.teambition.com/docs/apis/63a08188912d20d3b56b940a
    # 模块: 迭代 > 迭代锁定
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; sprintId, required=True, type=string
    def update_sprint_lock_v3(self, *, project_id, sprint_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if sprint_id is None:
            raise ApiError(None, 'missing_sprint_id')
        if sprint_id is not None:
            path_params['sprintId'] = sprint_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/sprint/{sprintId}/lock/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 迭代操作限制更新
    # Doc: https://open.teambition.com/docs/apis/63a08188912d20d3b56b946d
    # 模块: 迭代 > 迭代操作限制更新
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; sprintId, required=True, type=string
    def update_sprint_payload_v3(self, *, project_id, sprint_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if sprint_id is None:
            raise ApiError(None, 'missing_sprint_id')
        if sprint_id is not None:
            path_params['sprintId'] = sprint_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/sprint/{sprintId}/payload/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 重新开始迭代
    # Doc: https://open.teambition.com/docs/apis/63a08188912d20d3b56b94d3
    # 模块: 迭代 > 重新开始迭代
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; sprintId, required=True, type=string
    def restart_sprint_v3(self, *, project_id, sprint_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if sprint_id is None:
            raise ApiError(None, 'missing_sprint_id')
        if sprint_id is not None:
            path_params['sprintId'] = sprint_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/sprint/{sprintId}/restart', merged_headers, merged_query, merged_body, timeout)

    # 接口: 迭代搜索
    # Doc: https://open.teambition.com/docs/apis/6397f1dc912d20d3b572dc9d
    # 模块: 迭代 > 迭代搜索
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: q, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string; sprintIds, required=False, type=string
    def search_sprints_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, q=None, page_size=None, page_token=None, sprint_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if q is not None:
            query_params['q'] = q
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if sprint_ids is not None:
            query_params['sprintIds'] = sprint_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/sprint/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 开始迭代
    # Doc: https://open.teambition.com/docs/apis/63a08189912d20d3b56b9593
    # 模块: 迭代 > 开始迭代
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; sprintId, required=True, type=string
    def start_sprint_v3(self, *, project_id, sprint_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if sprint_id is None:
            raise ApiError(None, 'missing_sprint_id')
        if sprint_id is not None:
            path_params['sprintId'] = sprint_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/sprint/{sprintId}/start', merged_headers, merged_query, merged_body, timeout)

    # 接口: 迭代更新
    # Doc: https://open.teambition.com/docs/apis/63a08189912d20d3b56b95f6
    # 模块: 迭代 > 迭代更新
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; sprintId, required=True, type=string
    def update_sprint_v3(self, *, project_id, sprint_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if sprint_id is None:
            raise ApiError(None, 'missing_sprint_id')
        if sprint_id is not None:
            path_params['sprintId'] = sprint_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/sprint/{sprintId}/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 列出任务动态
    # Doc: https://open.teambition.com/docs/apis/6363bcfb912d20d3b56fb3f4
    # 模块: 任务动态 > 列出任务动态
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=string; actions, required=False, type=string; excludeActions, required=False, type=string; creatorIds, required=False, type=string; language, required=False, type=string; orderBy, required=False, type=string
    def list_task_activities_v3(self, *, task_id, authorization=None, x_tenant_id=None, x_tenant_type=None, page_size=None, page_token=None, actions=None, exclude_actions=None, creator_ids=None, language=None, order_by=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if actions is not None:
            query_params['actions'] = actions
        if exclude_actions is not None:
            query_params['excludeActions'] = exclude_actions
        if creator_ids is not None:
            query_params['creatorIds'] = creator_ids
        if language is not None:
            query_params['language'] = language
        if order_by is not None:
            query_params['orderBy'] = order_by
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/task/{taskId}/activity/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务进展
    # Doc: https://open.teambition.com/docs/apis/63ee3ea3912d20d3b543f315
    # 模块: 任务进展 > 创建任务进展
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def create_task_trace_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/task/{taskId}/trace/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取任务进展
    # Doc: https://open.teambition.com/docs/apis/6363bcfa912d20d3b56faed0
    # 模块: 任务进展 > 获取任务进展
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=string
    def get_task_traces_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/task/{taskId}/traces', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取任务关联列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a6fb
    # 模块: 任务关联 > 获取任务关联列表
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def get_task_links_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/tasks/{taskId}/objectlinks', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务关联
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a728
    # 模块: 任务关联 > 创建任务关联
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def create_task_link_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/tasks/{taskId}/objectlinks', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除任务关联
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a754
    # 模块: 任务关联 > 删除任务关联
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string; objectlinkId, required=True, type=string
    def delete_task_link_v3(self, *, task_id, objectlink_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        if objectlink_id is None:
            raise ApiError(None, 'missing_objectlink_id')
        if objectlink_id is not None:
            path_params['objectlinkId'] = objectlink_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/api/soa/tasks/{taskId}/objectlinks/{objectlinkId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索用户的任务
    # Doc: https://open.teambition.com/docs/apis/63ee4160912d20d3b54548a6
    # 模块: 用户任务 > 搜索用户的任务
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: roleTypes, required=True, type=string; tql, required=False, type=string; pageToken, required=False, type=string; pageSize, required=False, type=string
    def search_user_tasks_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, role_types, tql=None, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if role_types is None:
            raise ApiError(None, 'missing_role_types')
        if role_types is not None:
            query_params['roleTypes'] = role_types
        if tql is not None:
            query_params['tql'] = tql
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/usertasks/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建企业标签
    # Doc: https://open.teambition.com/docs/apis/63ee3ea2912d20d3b543f21f
    # 模块: 任务标签 > 创建企业标签
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_org_tag_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/tag/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索企业标签
    # Doc: https://open.teambition.com/docs/apis/63ee3ea2912d20d3b543f28b
    # 模块: 任务标签 > 搜索企业标签
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: q, required=False, type=string; tagIds, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def search_org_tags_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, q=None, tag_ids=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if q is not None:
            query_params['q'] = q
        if tag_ids is not None:
            query_params['tagIds'] = tag_ids
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/tag/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目标签
    # Doc: https://open.teambition.com/docs/apis/63e2386b912d20d3b5d3ef64
    # 模块: 任务标签 > 创建项目标签
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_project_tag_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/tag/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索项目标签
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49e83
    # 模块: 任务标签 > 搜索项目标签
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: q, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string; tagIds, required=False, type=string
    def search_project_tags_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, q=None, page_size=None, page_token=None, tag_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if q is not None:
            query_params['q'] = q
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if tag_ids is not None:
            query_params['tagIds'] = tag_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/tag/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除任务依赖
    # Doc: https://open.teambition.com/docs/apis/65e5c202912d20d3b50a63ad
    # 模块: 任务依赖 > 删除任务依赖
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: dependencyId, required=True, type=string
    def delete_task_dependency_v3(self, *, dependency_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if dependency_id is None:
            raise ApiError(None, 'missing_dependency_id')
        if dependency_id is not None:
            path_params['dependencyId'] = dependency_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/task/dependency/{dependencyId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务依赖
    # Doc: https://open.teambition.com/docs/apis/65bcb725912d20d3b57a1c76
    # 模块: 任务依赖 > 创建任务依赖
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_task_dependency_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/task/dependency/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取任务依赖
    # Doc: https://open.teambition.com/docs/apis/63613a18912d20d3b5296e6d
    # 模块: 任务依赖 > 获取任务依赖
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: taskId, required=True, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def get_task_dependencies_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, task_id, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            query_params['taskId'] = task_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/task/dependency', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除自定义字段，默认删除企业自定义字段，如果传递项目ID，则删除项目下自定义字段
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a4930c
    # 模块: 自定义字段 > 删除自定义字段，默认删除企业自定义字段，如果传递项目ID，则删除项目下自定义字段
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: customfieldId, required=True, type=string
    # Query 参数: projectId, required=False, type=string
    def delete_customfield_v3(self, *, customfield_id, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if customfield_id is None:
            raise ApiError(None, 'missing_customfield_id')
        if customfield_id is not None:
            path_params['customfieldId'] = customfield_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is not None:
            query_params['projectId'] = project_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/customfield/{customfieldId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 根据字段InstanceId更新任务自定义字段值(弃用)
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a545
    # 模块: 自定义字段 > 根据字段InstanceId更新任务自定义字段值(弃用)
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string; instanceId, required=True, type=string
    def update_task_cusom_field_by_instance_v3(self, *, task_id, instance_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        if instance_id is None:
            raise ApiError(None, 'missing_instance_id')
        if instance_id is not None:
            path_params['instanceId'] = instance_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/task/{taskId}/customfield-instance/{instanceId}/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务自定义字段值
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a579
    # 模块: 自定义字段 > 更新任务自定义字段值
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_cusom_field_v3(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/tasks/{taskId}/customfields/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务自定义字段值(弃用)
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a5a8
    # 模块: 自定义字段 > 更新任务自定义字段值(弃用)
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string; customfieldId, required=True, type=string
    def update_task_custom_field_v2(self, *, task_id, customfield_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        if customfield_id is None:
            raise ApiError(None, 'missing_customfield_id')
        if customfield_id is not None:
            path_params['customfieldId'] = customfield_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/tasks/{taskId}/customfields/{customfieldId}/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 根据自定义字段分类统计自定义字段数
    # Doc: https://open.teambition.com/docs/apis/63ee3ea2912d20d3b543ee9c
    # 模块: 自定义字段 > 根据自定义字段分类统计自定义字段数
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: categoryIds, required=False, type=string
    def count_by_category_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, category_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if category_ids is not None:
            query_params['categoryIds'] = category_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/customfield/count-by-category', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新层级字段选项
    # Doc: https://open.teambition.com/docs/apis/64057c9b912d20d3b5e63e6c
    # 模块: 自定义字段 > 更新层级字段选项
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: customfieldId, required=True, type=string
    # Query 参数: projectId, required=False, type=string
    def update_field_choices_v3(self, *, customfield_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if customfield_id is None:
            raise ApiError(None, 'missing_customfield_id')
        if customfield_id is not None:
            path_params['customfieldId'] = customfield_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is not None:
            query_params['projectId'] = project_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/customfield/{customfieldId}/choice/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目自定义字段(提交项目ID),创建企业自定义字段
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a492ca
    # 模块: 自定义字段 > 创建项目自定义字段(提交项目ID),创建企业自定义字段
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: projectId, required=False, type=string
    def create_project_customfield_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is not None:
            query_params['projectId'] = project_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/customfield/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索层级字段选项
    # Doc: https://open.teambition.com/docs/apis/64057c9b912d20d3b5e63df6
    # 模块: 自定义字段 > 搜索层级字段选项
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: customfieldId, required=True, type=string
    # Query 参数: projectId, required=False, type=string; q, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string; onlyLeaf, required=False, type=boolean; onlyOneDepth, required=False, type=boolean; prefixPath, required=False, type=string
    def search_field_choices_v3(self, *, customfield_id, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id=None, q=None, page_size=None, page_token=None, only_leaf=None, only_one_depth=None, prefix_path=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if customfield_id is None:
            raise ApiError(None, 'missing_customfield_id')
        if customfield_id is not None:
            path_params['customfieldId'] = customfield_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is not None:
            query_params['projectId'] = project_id
        if q is not None:
            query_params['q'] = q
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if only_leaf is not None:
            query_params['onlyLeaf'] = only_leaf
        if only_one_depth is not None:
            query_params['onlyOneDepth'] = only_one_depth
        if prefix_path is not None:
            query_params['prefixPath'] = prefix_path
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/customfield/{customfieldId}/choice/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索企业自定义字段
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49355
    # 模块: 自定义字段 > 搜索企业自定义字段
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: cfIds, required=False, type=string; projectIds, required=False, type=string; instanceIds, required=False, type=string; q, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def search_org_customfiled_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, cf_ids=None, project_ids=None, instance_ids=None, q=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if cf_ids is not None:
            query_params['cfIds'] = cf_ids
        if project_ids is not None:
            query_params['projectIds'] = project_ids
        if instance_ids is not None:
            query_params['instanceIds'] = instance_ids
        if q is not None:
            query_params['q'] = q
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/customfield/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新自定义字段，默认更新企业自定义字段，如果传递项目ID，则更新项目下自定义字段
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49391
    # 模块: 自定义字段 > 更新自定义字段，默认更新企业自定义字段，如果传递项目ID，则更新项目下自定义字段
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: customfieldId, required=True, type=string
    # Query 参数: projectId, required=False, type=string
    def update_customfield_v3(self, *, customfield_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if customfield_id is None:
            raise ApiError(None, 'missing_customfield_id')
        if customfield_id is not None:
            path_params['customfieldId'] = customfield_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is not None:
            query_params['projectId'] = project_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/v3/customfield/{customfieldId}/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 批量根据instanceId查询字段
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a497b9
    # 模块: 自定义字段 > 批量根据instanceId查询字段
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: instanceIds, required=True, type=string
    def batch_get_project_custom_filed_by_instance_ids_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, instance_ids, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if instance_ids is None:
            raise ApiError(None, 'missing_instance_ids')
        if instance_ids is not None:
            query_params['instanceIds'] = instance_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/customfield/get-by-instance', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索项目自定义字段
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a497f6
    # 模块: 自定义字段 > 搜索项目自定义字段
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: scope, required=False, type=string; q, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string; sfcId, required=False, type=string; cfIds, required=False, type=string; instanceIds, required=False, type=string; originalIds, required=False, type=string; subtype, required=False, type=string
    def search_project_custom_fileds_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, scope=None, q=None, page_size=None, page_token=None, sfc_id=None, cf_ids=None, instance_ids=None, original_ids=None, subtype=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if scope is not None:
            query_params['scope'] = scope
        if q is not None:
            query_params['q'] = q
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if sfc_id is not None:
            query_params['sfcId'] = sfc_id
        if cf_ids is not None:
            query_params['cfIds'] = cf_ids
        if instance_ids is not None:
            query_params['instanceIds'] = instance_ids
        if original_ids is not None:
            query_params['originalIds'] = original_ids
        if subtype is not None:
            query_params['subtype'] = subtype
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/customfield/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索企业自定义字段分类
    # Doc: https://open.teambition.com/docs/apis/63ee3ea2912d20d3b543ee57
    # 模块: 自定义字段分类 > 搜索企业自定义字段分类
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: q, required=False, type=string; categoryIds, required=False, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer
    def search_field_categories_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, q=None, category_ids=None, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if q is not None:
            query_params['q'] = q
        if category_ids is not None:
            query_params['categoryIds'] = category_ids
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/customfield-category/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 轻任务移动到项目中
    # Doc: https://open.teambition.com/docs/apis/6823ee2e912d20d3b52ae3da
    # 模块: 轻任务 > 轻任务移动到项目中
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def move_org_task_to_project(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/organization-task/{taskId}/move', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建计划工时
    # Doc: https://open.teambition.com/docs/apis/6321c6cf912d20d3b5a48f2c
    # 模块: 工时 > 创建计划工时
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    def create_plan_time(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/work-time-server/tbs/api/plan-time', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建实际工时
    # Doc: https://open.teambition.com/docs/apis/6321c6cf912d20d3b5a49058
    # 模块: 工时 > 创建实际工时
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    def create_work_time(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/work-time-server/tbs/api/work-time', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取单个计划工时详情
    # Doc: https://open.teambition.com/docs/apis/6321c6cf912d20d3b5a48f72
    # 模块: 工时 > 获取单个计划工时详情
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: plantimeId, required=True, type=string
    def get_plan_time_detail(self, *, plantime_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if plantime_id is None:
            raise ApiError(None, 'missing_plantime_id')
        if plantime_id is not None:
            path_params['plantimeId'] = plantime_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/work-time-server/tbs/api/plan-time/{plantimeId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取单个实际工时详情
    # Doc: https://open.teambition.com/docs/apis/6321c6cf912d20d3b5a49082
    # 模块: 工时 > 获取单个实际工时详情
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: worktimeId, required=True, type=string
    def get_work_time_detail(self, *, worktime_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if worktime_id is None:
            raise ApiError(None, 'missing_worktime_id')
        if worktime_id is not None:
            path_params['worktimeId'] = worktime_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/work-time-server/tbs/api/work-time/{worktimeId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新计划工时单条记录
    # Doc: https://open.teambition.com/docs/apis/640593c1bccdde0036d568f9
    # 模块: 工时 > 更新计划工时单条记录
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: plantimeId, required=True, type=string
    def update_plan_time(self, *, plantime_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if plantime_id is None:
            raise ApiError(None, 'missing_plantime_id')
        if plantime_id is not None:
            path_params['plantimeId'] = plantime_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/work-time-server/tbs/api/plan-time/{plantimeId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新实际工时单条记录
    # Doc: https://open.teambition.com/docs/apis/640594b7b07df7002be69f92
    # 模块: 工时 > 更新实际工时单条记录
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: worktimeId, required=True, type=string
    def update_work_time(self, *, worktime_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if worktime_id is None:
            raise ApiError(None, 'missing_worktime_id')
        if worktime_id is not None:
            path_params['worktimeId'] = worktime_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/work-time-server/tbs/api/work-time/{worktimeId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除计划工时单条记录
    # Doc: https://open.teambition.com/docs/apis/640d7cfa7b2cae002b71a567
    # 模块: 工时 > 删除计划工时单条记录
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: plantimeId, required=True, type=string
    def delete_plan_time(self, *, plantime_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if plantime_id is None:
            raise ApiError(None, 'missing_plantime_id')
        if plantime_id is not None:
            path_params['plantimeId'] = plantime_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/work-time-server/tbs/api/plan-time/{plantimeId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除实际工时单条记录
    # Doc: https://open.teambition.com/docs/apis/6405ce05b07df7002be7613d
    # 模块: 工时 > 删除实际工时单条记录
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: worktimeId, required=True, type=string
    def delete_work_time(self, *, worktime_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if worktime_id is None:
            raise ApiError(None, 'missing_worktime_id')
        if worktime_id is not None:
            path_params['worktimeId'] = worktime_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/work-time-server/tbs/api/work-time/{worktimeId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取单个任务的计划工时列表
    # Doc: https://open.teambition.com/docs/apis/6321c6cf912d20d3b5a48fa1
    # 模块: 工时 > 获取单个任务的计划工时列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=False, type=string
    # Path 参数: taskId, required=True, type=string
    def list_task_plan_times(self, *, task_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/work-time-server/tbs/api/plan-time/list/task/{taskId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取单个任务的实际工时列表
    # Doc: https://open.teambition.com/docs/apis/6321c6cf912d20d3b5a490b3
    # 模块: 工时 > 获取单个任务的实际工时列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=False, type=string
    # Path 参数: taskId, required=True, type=string
    def list_task_work_times(self, *, task_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/work-time-server/tbs/api/work-time/list/task/{taskId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取单个任务的计划工时总和
    # Doc: https://open.teambition.com/docs/apis/6321c6cf912d20d3b5a48fd3
    # 模块: 工时 > 获取单个任务的计划工时总和
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def sum_task_plan_time(self, *, task_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/work-time-server/tbs/api/plan-time/aggregation/task/{taskId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取单个任务的实际工时总和
    # Doc: https://open.teambition.com/docs/apis/6321c6cf912d20d3b5a490e1
    # 模块: 工时 > 获取单个任务的实际工时总和
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def sum_task_work_time(self, *, task_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/work-time-server/tbs/api/work-time/aggregation/task/{taskId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取一定时间内订阅的指定用户的计划工时聚合数
    # Doc: https://open.teambition.com/docs/apis/6321c6cf912d20d3b5a4901c
    # 模块: 工时 > 获取一定时间内订阅的指定用户的计划工时聚合数
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def aggregate_user_plan_time(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/work-time-server/tbs/api/plan-time/aggregation/dates-users', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取一定时间内订阅的指定用户的实际工时聚合数据
    # Doc: https://open.teambition.com/docs/apis/6321c6cf912d20d3b5a49110
    # 模块: 工时 > 获取一定时间内订阅的指定用户的实际工时聚合数据
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def aggregate_user_work_time(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/work-time-server/tbs/api/work-time/aggregation/dates-users', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取用户所有计划工时详情数据
    # Doc: https://open.teambition.com/docs/apis/6376eefa912d20d3b59cde89
    # 模块: 工时 > 获取用户所有计划工时详情数据
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: userId, required=True, type=string; pageToken, required=True, type=string; pageSize, required=True, type=string; startDate, required=True, type=string; endDate, required=True, type=string
    def list_plan_times(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, user_id, page_token, page_size, start_date, end_date, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_id is None:
            raise ApiError(None, 'missing_user_id')
        if user_id is not None:
            query_params['userId'] = user_id
        if page_token is None:
            raise ApiError(None, 'missing_page_token')
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is None:
            raise ApiError(None, 'missing_page_size')
        if page_size is not None:
            query_params['pageSize'] = page_size
        if start_date is None:
            raise ApiError(None, 'missing_start_date')
        if start_date is not None:
            query_params['startDate'] = start_date
        if end_date is None:
            raise ApiError(None, 'missing_end_date')
        if end_date is not None:
            query_params['endDate'] = end_date
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/work-time-server/tbs/api/plan-time/query/getPlanTimes', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取用户所有实际工时详情数据
    # Doc: https://open.teambition.com/docs/apis/6376eefa912d20d3b59cdeee
    # 模块: 工时 > 获取用户所有实际工时详情数据
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: userId, required=True, type=string; pageToken, required=True, type=string; pageSize, required=True, type=string; startDate, required=True, type=string; endDate, required=True, type=string
    def list_work_times(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, user_id, page_token, page_size, start_date, end_date, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_id is None:
            raise ApiError(None, 'missing_user_id')
        if user_id is not None:
            query_params['userId'] = user_id
        if page_token is None:
            raise ApiError(None, 'missing_page_token')
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is None:
            raise ApiError(None, 'missing_page_size')
        if page_size is not None:
            query_params['pageSize'] = page_size
        if start_date is None:
            raise ApiError(None, 'missing_start_date')
        if start_date is not None:
            query_params['startDate'] = start_date
        if end_date is None:
            raise ApiError(None, 'missing_end_date')
        if end_date is not None:
            query_params['endDate'] = end_date
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/work-time-server/tbs/api/work-time/query/getWorkTimes', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建实际工时审批对象
    # Doc: https://open.teambition.com/docs/apis/64337954e66e7e002b322169
    # 模块: 工时 > 创建实际工时审批对象
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    def create_work_time_approval(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/work-time-server/tbs/api/approve/submit-worktime', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新工时审批对象
    # Doc: https://open.teambition.com/docs/apis/6433c0d2e66e7e002b32b7d3
    # 模块: 工时 > 更新工时审批对象
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: openId, required=True, type=string
    def update_work_time_approval(self, *, open_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if open_id is None:
            raise ApiError(None, 'missing_open_id')
        if open_id is not None:
            path_params['openId'] = open_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/work-time-server/tbs/api/approve/{openId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新工时企业人天的最大填报时间限制
    # Doc: https://open.teambition.com/docs/apis/66166278912d20d3b5b0af37
    # 模块: 工时 > 更新工时企业人天的最大填报时间限制
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    def update_work_time_limit(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/work-time-server/tbs/api/restriction', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a287
    # 模块: 项目 > 更新项目
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def update_project_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 根据ID获取任务类型信息V2
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b2e0
    # 模块: 项目 > 根据ID获取任务类型信息V2
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: id, required=True, type=string
    # Query 参数: templateId, required=True, type=string
    def get_template_v2(self, *, id, authorization=None, x_tenant_id=None, x_tenant_type=None, template_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if id is None:
            raise ApiError(None, 'missing_id')
        if id is not None:
            path_params['id'] = id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if template_id is None:
            raise ApiError(None, 'missing_template_id')
        if template_id is not None:
            query_params['templateId'] = template_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v2/scenariofieldconfigs/{id}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取自定义字段V2
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b366
    # 模块: 项目 > 获取自定义字段V2
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: id, required=False, type=string
    # Query 参数: cfId, required=True, type=string; projectId, required=False, type=string
    def get_custom_field_v2(self, *, id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, cf_id, project_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if id is not None:
            path_params['id'] = id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if cf_id is None:
            raise ApiError(None, 'missing_cf_id')
        if cf_id is not None:
            query_params['cfId'] = cf_id
        if project_id is not None:
            query_params['projectId'] = project_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v2/customfields/{id}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务字段信息
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b391
    # 模块: 项目 > 更新任务字段信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: taskId, required=False, type=string; customfieldId, required=False, type=string
    def update_task_custom_field(self, *, task_id=None, customfield_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is not None:
            path_params['taskId'] = task_id
        if customfield_id is not None:
            path_params['customfieldId'] = customfield_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/tasks/{taskId}/customfields/{customfieldId}/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49780
    # 模块: 项目 > 创建项目
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: organizationId, required=False, type=string
    def create_project_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, organization_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if organization_id is not None:
            query_params['organizationId'] = organization_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取用户参与项目
    # Doc: https://open.teambition.com/docs/apis/6321c912912d20d3b5a6beb7
    # 模块: 项目 > 获取用户参与项目
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: projectIds, required=False, type=string; projectRoleLevels, required=False, type=string; sortBy, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def list_user_projects_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_ids=None, project_role_levels=None, sort_by=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_ids is not None:
            query_params['projectIds'] = project_ids
        if project_role_levels is not None:
            query_params['projectRoleLevels'] = project_role_levels
        if sort_by is not None:
            query_params['sortBy'] = sort_by
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/query-user-joined', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取异步 job 执行结果
    # Doc: https://open.teambition.com/docs/apis/6501ad12912d20d3b50846fc
    # 模块: 项目 > 获取异步 job 执行结果
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: keys, required=True, type=string
    def get_async_job_result_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, keys, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if keys is None:
            raise ApiError(None, 'missing_keys')
        if keys is not None:
            query_params['keys'] = keys
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/async-job/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 通过TQL搜索项目
    # Doc: https://open.teambition.com/docs/apis/6728570f912d20d3b53ed2ea
    # 模块: 项目 > 通过TQL搜索项目
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: tql, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string; includeTemplate, required=False, type=boolean
    def search_projects_tql(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, tql=None, page_size=None, page_token=None, include_template=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if tql is not None:
            query_params['tql'] = tql
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if include_template is not None:
            query_params['includeTemplate'] = include_template
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目编号
    # Doc: https://open.teambition.com/docs/apis/6808506d912d20d3b5bfe486
    # 模块: 项目 > 更新项目编号
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def update_project_code(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/unique-id-prefix', merged_headers, merged_query, merged_body, timeout)

    # 接口: 项目放入回收站
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a496ed
    # 模块: 项目 > 项目放入回收站
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def archive_project_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/archive', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建缺陷分类
    # Doc: https://open.teambition.com/docs/apis/682c1944912d20d3b5a29c8c
    # 模块: 项目 > 创建缺陷分类
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_bug_group(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/bug/commongroup/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取缺陷分类列表
    # Doc: https://open.teambition.com/docs/apis/66b4ae32912d20d3b5840871
    # 模块: 项目 > 获取缺陷分类列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: commongroupIds, required=False, type=string; parentCommongroupId, required=False, type=string; pageSize, required=False, type=string; pageToken, required=False, type=string
    def list_bug_groups(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, commongroup_ids=None, parent_commongroup_id=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if commongroup_ids is not None:
            query_params['commongroupIds'] = commongroup_ids
        if parent_commongroup_id is not None:
            query_params['parentCommongroupId'] = parent_commongroup_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/bug/commongroup', merged_headers, merged_query, merged_body, timeout)

    # 接口: 异步复制项目
    # Doc: https://open.teambition.com/docs/apis/64e810ff912d20d3b58fa8bc
    # 模块: 项目 > 异步复制项目
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: waitForCompletion, required=False, type=boolean
    def copy_project_async_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, wait_for_completion=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if wait_for_completion is not None:
            query_params['waitForCompletion'] = wait_for_completion
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/copy-async', merged_headers, merged_query, merged_body, timeout)

    # 接口: 复制项目
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49724
    # 模块: 项目 > 复制项目
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: waitForCompletion, required=False, type=boolean
    def copy_project_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, wait_for_completion=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if wait_for_completion is not None:
            query_params['waitForCompletion'] = wait_for_completion
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/copy', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目
    # Doc: https://open.teambition.com/docs/apis/66e00a73912d20d3b5a1593b
    # 模块: 项目 > 删除项目
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def delete_project_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目组织架构图
    # Doc: https://open.teambition.com/docs/apis/6808506d912d20d3b5bfe3a5
    # 模块: 项目 > 获取项目组织架构图
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def get_project_org_chart(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/preference/project-team', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查看项目的项目分组
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49a2e
    # 模块: 项目 > 查看项目的项目分组
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def get_project_tags_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/project-tag', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目的项目分组
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49a5c
    # 模块: 项目 > 更新项目的项目分组
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def update_project_tags_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/project-tag', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建需求分类
    # Doc: https://open.teambition.com/docs/apis/682c1948912d20d3b5a2b50e
    # 模块: 项目 > 创建需求分类
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_story_group(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/story/commongroup/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取需求分类列表
    # Doc: https://open.teambition.com/docs/apis/6360900d912d20d3b5bb02a6
    # 模块: 项目 > 获取需求分类列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: commongroupIds, required=False, type=string; parentCommongroupId, required=False, type=string; pageSize, required=False, type=string; pageToken, required=False, type=string
    def list_story_groups_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, commongroup_ids=None, parent_commongroup_id=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if commongroup_ids is not None:
            query_params['commongroupIds'] = commongroup_ids
        if parent_commongroup_id is not None:
            query_params['parentCommongroupId'] = parent_commongroup_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/story/commongroup', merged_headers, merged_query, merged_body, timeout)

    # 接口: 恢复归档项目
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49e13
    # 模块: 项目 > 恢复归档项目
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def restore_project_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/suspend-restore', merged_headers, merged_query, merged_body, timeout)

    # 接口: 归档项目
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49e41
    # 模块: 项目 > 归档项目
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def suspend_project_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/suspend', merged_headers, merged_query, merged_body, timeout)

    # 接口: 从模板创建项目
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49753
    # 模块: 项目 > 从模板创建项目
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: organizationId, required=False, type=string; waitForCompletion, required=False, type=boolean
    def create_project_from_template_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, organization_id=None, wait_for_completion=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if organization_id is not None:
            query_params['organizationId'] = organization_id
        if wait_for_completion is not None:
            query_params['waitForCompletion'] = wait_for_completion
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/create-from-template', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49aa7
    # 模块: 项目 > 查询项目
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=False, type=string
    # Query 参数: projectIds, required=False, type=string; name, required=False, type=string; uniqueIdPrefix, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string; sourceId, required=False, type=string; visible, required=False, type=string; includeTemplate, required=False, type=boolean
    def query_projects_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, project_ids=None, name=None, unique_id_prefix=None, page_size=None, page_token=None, source_id=None, visible=None, include_template=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        if project_ids is not None:
            query_params['projectIds'] = project_ids
        if name is not None:
            query_params['name'] = name
        if unique_id_prefix is not None:
            query_params['uniqueIdPrefix'] = unique_id_prefix
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if source_id is not None:
            query_params['sourceId'] = source_id
        if visible is not None:
            query_params['visible'] = visible
        if include_template is not None:
            query_params['includeTemplate'] = include_template
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目所属项目集id
    # Doc: https://open.teambition.com/docs/apis/67d0f72e912d20d3b5f09e35
    # 模块: 项目 > 查询项目所属项目集id
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def get_project_program(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/program/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目的表格自定义字段
    # Doc: https://open.teambition.com/docs/apis/682c18da912d20d3b5a16e8c
    # 模块: 项目 > 获取项目的表格自定义字段
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: customfieldId, required=True, type=string
    def get_project_table_custom_field(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, customfield_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if customfield_id is None:
            raise ApiError(None, 'missing_customfield_id')
        if customfield_id is not None:
            query_params['customfieldId'] = customfield_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/customfield/table', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目的表格自定义字段
    # Doc: https://open.teambition.com/docs/apis/682c18da912d20d3b5a16eea
    # 模块: 项目 > 更新项目的表格自定义字段
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def update_project_table_custom_field(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/customfield/table/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目模版
    # Doc: https://open.teambition.com/docs/apis/66431ec5912d20d3b5436e4c
    # 模块: 项目模板 > 创建项目模版
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_project_template_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project-template/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目模版
    # Doc: https://open.teambition.com/docs/apis/6643341a912d20d3b58ebb5e
    # 模块: 项目模板 > 删除项目模版
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: templateId, required=True, type=string
    def delete_project_template_v3(self, *, template_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if template_id is None:
            raise ApiError(None, 'missing_template_id')
        if template_id is not None:
            path_params['templateId'] = template_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project-template/{templateId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 修改项目模板基本信息
    # Doc: https://open.teambition.com/docs/apis/66693d97912d20d3b5ee5e9c
    # 模块: 项目模板 > 修改项目模板基本信息
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectTemplateId, required=True, type=string
    def update_project_template_info_v3(self, *, project_template_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_template_id is None:
            raise ApiError(None, 'missing_project_template_id')
        if project_template_id is not None:
            path_params['projectTemplateId'] = project_template_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project-template/{projectTemplateId}/info', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索企业项目模板
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a30f
    # 模块: 项目模板 > 搜索企业项目模板
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: ptIds, required=False, type=string; projectIds, required=False, type=string; includeDraft, required=False, type=boolean; q, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def search_project_templates_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, pt_ids=None, project_ids=None, include_draft=None, q=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if pt_ids is not None:
            query_params['ptIds'] = pt_ids
        if project_ids is not None:
            query_params['projectIds'] = project_ids
        if include_draft is not None:
            query_params['includeDraft'] = include_draft
        if q is not None:
            query_params['q'] = q
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project-template/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目任务
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49ec1
    # 模块: 项目任务 > 查询项目任务
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: q, required=False, type=string; includeArchived, required=False, type=boolean; pageToken, required=False, type=string; pageSize, required=False, type=integer
    def search_project_tasks_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, q=None, include_archived=None, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if q is not None:
            query_params['q'] = q
        if include_archived is not None:
            query_params['includeArchived'] = include_archived
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/task/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 计数项目任务
    # Doc: https://open.teambition.com/docs/apis/6646e45a912d20d3b576c01a
    # 模块: 项目任务 > 计数项目任务
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: q, required=False, type=string; includeArchived, required=False, type=boolean
    def count_project_tasks_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, q=None, include_archived=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if q is not None:
            query_params['q'] = q
        if include_archived is not None:
            query_params['includeArchived'] = include_archived
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/task/count', merged_headers, merged_query, merged_body, timeout)

    # 接口: 修改项目分组
    # Doc: https://open.teambition.com/docs/apis/6363bcfb912d20d3b56fb36f
    # 模块: 项目分组 > 修改项目分组
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectTagId, required=True, type=string
    def update_project_group_v3(self, *, project_tag_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_tag_id is None:
            raise ApiError(None, 'missing_project_tag_id')
        if project_tag_id is not None:
            path_params['projectTagId'] = project_tag_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project-tag/{projectTagId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目分组
    # Doc: https://open.teambition.com/docs/apis/6363bcfb912d20d3b56fb3b4
    # 模块: 项目分组 > 删除项目分组
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectTagId, required=True, type=string
    def delete_project_group_v3(self, *, project_tag_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_tag_id is None:
            raise ApiError(None, 'missing_project_tag_id')
        if project_tag_id is not None:
            path_params['projectTagId'] = project_tag_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/api/soa/project-tag/{projectTagId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目分组
    # Doc: https://open.teambition.com/docs/apis/6363b54f912d20d3b567d83b
    # 模块: 项目分组 > 创建项目分组
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_project_group_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project-tag', merged_headers, merged_query, merged_body, timeout)

    # 接口: 根据项目分组 ID 查询项目
    # Doc: https://open.teambition.com/docs/apis/66600ca7912d20d3b57431b0
    # 模块: 项目分组 > 根据项目分组 ID 查询项目
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectTagId, required=True, type=string
    # Query 参数: organizationId, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string; includeSuspended, required=False, type=boolean
    def query_group_projects(self, *, project_tag_id, authorization=None, x_tenant_id=None, x_tenant_type=None, organization_id=None, page_size=None, page_token=None, include_suspended=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_tag_id is None:
            raise ApiError(None, 'missing_project_tag_id')
        if project_tag_id is not None:
            path_params['projectTagId'] = project_tag_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if organization_id is not None:
            query_params['organizationId'] = organization_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if include_suspended is not None:
            query_params['includeSuspended'] = include_suspended
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project-tag/{projectTagId}/project/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目分组成员
    # Doc: https://open.teambition.com/docs/apis/6646e45a912d20d3b576c2f0
    # 模块: 项目分组 > 创建项目分组成员
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectTagId, required=True, type=string
    def add_project_group_member_v3(self, *, project_tag_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_tag_id is None:
            raise ApiError(None, 'missing_project_tag_id')
        if project_tag_id is not None:
            path_params['projectTagId'] = project_tag_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project-tag/{projectTagId}/member/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目分组成员
    # Doc: https://open.teambition.com/docs/apis/664ffdf1912d20d3b5897a22
    # 模块: 项目分组 > 删除项目分组成员
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectTagId, required=True, type=string
    def remove_project_group_member_v3(self, *, project_tag_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_tag_id is None:
            raise ApiError(None, 'missing_project_tag_id')
        if project_tag_id is not None:
            path_params['projectTagId'] = project_tag_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project-tag/{projectTagId}/member/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目分组成员列表
    # Doc: https://open.teambition.com/docs/apis/6646e45a912d20d3b576c3fd
    # 模块: 项目分组 > 获取项目分组成员列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectTagId, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=string
    def list_project_group_members_v3(self, *, project_tag_id, authorization=None, x_tenant_id=None, x_tenant_type=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_tag_id is None:
            raise ApiError(None, 'missing_project_tag_id')
        if project_tag_id is not None:
            path_params['projectTagId'] = project_tag_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project-tag/{projectTagId}/member/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目分组成员权限
    # Doc: https://open.teambition.com/docs/apis/664ffdf1912d20d3b5897b32
    # 模块: 项目分组 > 更新项目分组成员权限
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectTagId, required=True, type=string
    def update_project_group_member_permission_v3(self, *, project_tag_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_tag_id is None:
            raise ApiError(None, 'missing_project_tag_id')
        if project_tag_id is not None:
            path_params['projectTagId'] = project_tag_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project-tag/{projectTagId}/member/permissions/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目分组
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a2c7
    # 模块: 项目分组 > 查询项目分组
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: organizationId, required=False, type=string; ids, required=False, type=string; parentProjectTagId, required=False, type=string; q, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def query_project_groups_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, organization_id=None, ids=None, parent_project_tag_id=None, q=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if organization_id is not None:
            query_params['organizationId'] = organization_id
        if ids is not None:
            query_params['ids'] = ids
        if parent_project_tag_id is not None:
            query_params['parentProjectTagId'] = parent_project_tag_id
        if q is not None:
            query_params['q'] = q
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project-tag/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 安装项目应用
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49662
    # 模块: 项目应用 > 安装项目应用
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; appId, required=True, type=string
    def install_project_app_v3(self, *, project_id, app_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if app_id is None:
            raise ApiError(None, 'missing_app_id')
        if app_id is not None:
            path_params['appId'] = app_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/application/{appId}/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目应用
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49691
    # 模块: 项目应用 > 删除项目应用
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; appId, required=True, type=string
    def uninstall_project_app_v3(self, *, project_id, app_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if app_id is None:
            raise ApiError(None, 'missing_app_id')
        if app_id is not None:
            path_params['appId'] = app_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/application/{appId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目应用列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a496c1
    # 模块: 项目应用 > 查询项目应用列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: appIds, required=False, type=string; scope, required=False, type=string
    def list_project_apps_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, app_ids=None, scope=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if app_ids is not None:
            query_params['appIds'] = app_ids
        if scope is not None:
            query_params['scope'] = scope
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/application/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目成员 v2
    # Doc: https://open.teambition.com/docs/apis/6363bcfa912d20d3b56faf07
    # 模块: 项目成员 > 创建项目成员 v2
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def add_project_members_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v2/project/{projectId}/member/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目成员(弃用)
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a498c0
    # 模块: 项目成员 > 创建项目成员(弃用)
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_project_member_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/member/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目成员
    # Doc: https://open.teambition.com/docs/apis/63e23a3e912d20d3b5d599a8
    # 模块: 项目成员 > 删除项目成员
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def delete_project_member_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/member/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目成员列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49906
    # 模块: 项目成员 > 获取项目成员列表
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: userIds, required=False, type=string; projectRoleId, required=False, type=string; limit, required=False, type=integer; skip, required=False, type=integer; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def list_project_members_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, user_ids=None, project_role_id=None, limit=None, skip=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_ids is not None:
            query_params['userIds'] = user_ids
        if project_role_id is not None:
            query_params['projectRoleId'] = project_role_id
        if limit is not None:
            query_params['limit'] = limit
        if skip is not None:
            query_params['skip'] = skip
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/member', merged_headers, merged_query, merged_body, timeout)

    # 接口: 修改项目成员的角色
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49942
    # 模块: 项目成员 > 修改项目成员的角色
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def assign_member_role_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/member/role/assign', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目成员角色（包含权限穿透角色）
    # Doc: https://open.teambition.com/docs/apis/6363bcfb912d20d3b56fafcb
    # 模块: 项目成员 > 获取项目成员角色（包含权限穿透角色）
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: userIds, required=False, type=string
    def get_member_roles_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, user_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_ids is not None:
            query_params['userIds'] = user_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/member-role', merged_headers, merged_query, merged_body, timeout)

    # 接口: 引入企业后台项目角色到项目
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a49ae8
    # 模块: 项目成员 > 引入企业后台项目角色到项目
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_role_from_template_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/role/create-by-project-role', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目角色
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49b28
    # 模块: 项目成员 > 创建项目角色
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_project_role_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/role/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目角色列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49b8f
    # 模块: 项目成员 > 获取项目角色列表
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=string; level, required=False, type=number; includeHidden, required=False, type=boolean
    def list_project_roles_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, page_size=None, page_token=None, level=None, include_hidden=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if level is not None:
            query_params['level'] = level
        if include_hidden is not None:
            query_params['includeHidden'] = include_hidden
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/role', merged_headers, merged_query, merged_body, timeout)

    # 接口: 移除项目角色
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49b61
    # 模块: 项目成员 > 移除项目角色
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; roleId, required=True, type=string
    def delete_project_role_v3(self, *, project_id, role_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if role_id is None:
            raise ApiError(None, 'missing_role_id')
        if role_id is not None:
            path_params['roleId'] = role_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/role/{roleId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 修改项目角色的权限项
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49bca
    # 模块: 项目成员 > 修改项目角色的权限项
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; roleId, required=True, type=string
    def update_role_permissions_v3(self, *, project_id, role_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if role_id is None:
            raise ApiError(None, 'missing_role_id')
        if role_id is not None:
            path_params['roleId'] = role_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/role/{roleId}/permission/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除企业后台项目角色
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a399
    # 模块: 项目角色 > 删除企业后台项目角色
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: roleId, required=True, type=string
    def delete_org_project_role_v3(self, *, role_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if role_id is None:
            raise ApiError(None, 'missing_role_id')
        if role_id is not None:
            path_params['roleId'] = role_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project-role/{roleId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业后台项目角色
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a3d2
    # 模块: 项目角色 > 获取企业后台项目角色
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: organizationId, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def list_org_project_roles_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, organization_id=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if organization_id is not None:
            query_params['organizationId'] = organization_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project-role/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新企业后台项目角色
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a40e
    # 模块: 项目角色 > 更新企业后台项目角色
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: roleId, required=True, type=string
    def update_org_project_role_v3(self, *, role_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if role_id is None:
            raise ApiError(None, 'missing_role_id')
        if role_id is not None:
            path_params['roleId'] = role_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project-role/{roleId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建企业后台项目角色
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a356
    # 模块: 项目角色 > 创建企业后台项目角色
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_org_project_role_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project-role/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 修改项目角色名称
    # Doc: https://open.teambition.com/docs/apis/69395af592244c2db32d6dc3
    # 模块: 项目角色 > 修改项目角色名称
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; roleId, required=True, type=string
    def post_v3_project_role_name_update(self, *, project_id, role_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if role_id is None:
            raise ApiError(None, 'missing_role_id')
        if role_id is not None:
            path_params['roleId'] = role_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/role/{roleId}/name/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目关联列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a4996f
    # 模块: 项目关联 > 获取项目关联列表
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def get_project_links_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/projects/{projectId}/objectlinks', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目关联
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a499a5
    # 模块: 项目关联 > 创建项目关联
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_project_link_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/projects/{projectId}/objectlinks', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目关联
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a499df
    # 模块: 项目关联 > 删除项目关联
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; objectlinkId, required=True, type=string
    def delete_project_link_v3(self, *, project_id, objectlink_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if objectlink_id is None:
            raise ApiError(None, 'missing_objectlink_id')
        if objectlink_id is not None:
            path_params['objectlinkId'] = objectlink_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/api/soa/projects/{projectId}/objectlinks/{objectlinkId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目「默认任务提醒」列表
    # Doc: https://open.teambition.com/docs/apis/63292c59912d20d3b5da9e3c
    # 模块: 项目设置 > 获取项目「默认任务提醒」列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=string
    def list_project_reminders_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/reminder/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目概览自定义字段位置
    # Doc: https://open.teambition.com/docs/apis/671f8c7fff36bd665c8084cb
    # 模块: 项目概览 > 更新项目概览自定义字段位置
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: projectId, required=True, type=string; customfieldLinkId, required=True, type=string
    def update_project_custom_field_position(self, *, project_id, customfield_link_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if customfield_link_id is None:
            raise ApiError(None, 'missing_customfield_link_id')
        if customfield_link_id is not None:
            path_params['customfieldLinkId'] = customfield_link_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/soa/projects/{projectId}/customfieldlinks/{customfieldLinkId}/pos', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目状态
    # Doc: https://open.teambition.com/docs/apis/63e2387a912d20d3b5d3fe38
    # 模块: 项目概览 > 创建项目状态
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_project_status_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/status/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目概览自定义字段
    # Doc: https://open.teambition.com/docs/apis/637f7783912d20d3b5886bf1
    # 模块: 项目概览 > 删除项目概览自定义字段
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def remove_status_custom_field_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/status/customfield/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目概览自定义字段(弃用)
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49d6f
    # 模块: 项目概览 > 删除项目概览自定义字段(弃用)
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; customfieldId, required=True, type=string
    def delete_status_custom_field_v3(self, *, project_id, customfield_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if customfield_id is None:
            raise ApiError(None, 'missing_customfield_id')
        if customfield_id is not None:
            path_params['customfieldId'] = customfield_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/status/customfield/{customfieldId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目概览字段分组列表
    # Doc: https://open.teambition.com/docs/apis/66e00a73912d20d3b5a15b19
    # 模块: 项目概览 > 查询项目概览字段分组列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def list_status_field_groups_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/status/field-group/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目概览字段分组列表
    # Doc: https://open.teambition.com/docs/apis/66e00a73912d20d3b5a15ba2
    # 模块: 项目概览 > 更新项目概览字段分组列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def update_status_field_groups_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/status/field-group', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目概览自定义字段
    # Doc: https://open.teambition.com/docs/apis/677b650d912d20d3b5330978
    # 模块: 项目概览 > 更新项目概览自定义字段
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def update_status_custom_field_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/status/customfield/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目状态和状态历史
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49dd1
    # 模块: 项目概览 > 查询项目状态和状态历史
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: pageToken, required=False, type=string; pageSize, required=False, type=integer; renderHtml, required=False, type=boolean; htmlExpireSeconds, required=False, type=integer
    def list_project_statuses_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, page_token=None, page_size=None, render_html=None, html_expire_seconds=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        if render_html is not None:
            query_params['renderHtml'] = render_html
        if html_expire_seconds is not None:
            query_params['htmlExpireSeconds'] = html_expire_seconds
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/status/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目概览自定义字段值
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49d3f
    # 模块: 项目概览 > 更新项目概览自定义字段值
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_status_custom_field_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/status/customfield/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目概览自定义字段列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49d9d
    # 模块: 项目概览 > 查询项目概览自定义字段列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def list_status_custom_fields_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/status/customfield/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取License名额分配列表
    # Doc: https://open.teambition.com/docs/apis/6364d27b912d20d3b5f654a5
    # 模块: 名额 > 获取License名额分配列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: orgId, required=True, type=string; pageSize, required=True, type=string; pageToken, required=True, type=string
    def list_license_allocations(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, org_id, page_size, page_token, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if org_id is None:
            raise ApiError(None, 'missing_org_id')
        if org_id is not None:
            query_params['orgId'] = org_id
        if page_size is None:
            raise ApiError(None, 'missing_page_size')
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is None:
            raise ApiError(None, 'missing_page_token')
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v1/open/seat/project/member/allocated', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建名额分配规则
    # Doc: https://open.teambition.com/docs/apis/649aa48d11b042002ab6f10c
    # 模块: 名额 > 创建名额分配规则
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; x-operator-id, required=True, type=string
    # Query 参数: orgId, required=True, type=string; userId, required=True, type=string
    def create_quota_rule(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, org_id, user_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        query_params = {}
        if org_id is None:
            raise ApiError(None, 'missing_org_id')
        if org_id is not None:
            query_params['orgId'] = org_id
        if user_id is None:
            raise ApiError(None, 'missing_user_id')
        if user_id is not None:
            query_params['userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v1/open/seat/project/allocate', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建名额用户分配规则
    # Doc: https://open.teambition.com/docs/apis/693a915c0d5a377fcc409744
    # 模块: 名额 > 创建名额用户分配规则
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Query 参数: userId, required=True, type=string
    def create_seat_user_rule(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, user_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        if user_id is None:
            raise ApiError(None, 'missing_user_id')
        if user_id is not None:
            query_params['userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v1/open/seat/rule/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 按人维度汇总工时
    # Doc: https://open.teambition.com/docs/apis/63a4237d912d20d3b57fbbc4
    # 模块: 统计 > 按人维度汇总工时
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def sum_work_time_by_user(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/open/project/{projectId}/statistics/worktime', merged_headers, merged_query, merged_body, timeout)

    # 接口: 计算项目总工时
    # Doc: https://open.teambition.com/docs/apis/63a4237d912d20d3b57fbd65
    # 模块: 统计 > 计算项目总工时
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def sum_project_work_time(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/open/project/{projectId}/statistics/worktime/total', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业数据快照
    # Doc: https://open.teambition.com/docs/apis/6899bb1392244c2db3217d70
    # 模块: 统计 > 获取企业数据快照
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: organizationId, required=True, type=string
    # Query 参数: date, required=True, type=string
    def get_data_export_v2_organization_csvsnapshot(self, *, organization_id, authorization=None, x_tenant_id=None, x_tenant_type=None, date, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if organization_id is None:
            raise ApiError(None, 'missing_organization_id')
        if organization_id is not None:
            path_params['organizationId'] = organization_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if date is None:
            raise ApiError(None, 'missing_date')
        if date is not None:
            query_params['date'] = date
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v2/organization/{organizationId}/csvSnapshot', merged_headers, merged_query, merged_body, timeout)

    # 接口: 通过projectid查询关联的全员可见的群聊ids
    # Doc: https://open.teambition.com/docs/apis/6378b1e6912d20d3b517bea6
    # 模块: 群聊 > 通过projectid查询关联的全员可见的群聊ids
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: projectId, required=True, type=string
    def get_binding_cids_by_project_id(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            query_params['projectId'] = project_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/tbs/api/getBindingCidsByProjectId', merged_headers, merged_query, merged_body, timeout)

    # 接口: 根据群聊cid获取绑定的项目projectid
    # Doc: https://open.teambition.com/docs/apis/6378b1e6912d20d3b517bf09
    # 模块: 群聊 > 根据群聊cid获取绑定的项目projectid
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: cid, required=True, type=string
    def get_binding_project_ids_by_cid(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, cid, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if cid is None:
            raise ApiError(None, 'missing_cid')
        if cid is not None:
            query_params['cid'] = cid
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/tbs/api/getBindingProjectIdsByCid', merged_headers, merged_query, merged_body, timeout)

    # 接口: 项目关联绑定钉钉群聊
    # Doc: https://open.teambition.com/docs/apis/65f95b1bdfa703a68f96c05e
    # 模块: 群聊 > 项目关联绑定钉钉群聊
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    def bind_project_group(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/tbs/api/group/bindProject', merged_headers, merged_query, merged_body, timeout)

    # 接口: 通过taskId查询该任务关联的任务群Id
    # Doc: https://open.teambition.com/docs/apis/664c9212e678cdcec87811ba
    # 模块: 群聊 > 通过taskId查询该任务关联的任务群Id
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: taskId, required=True, type=string
    def get_binding_cid_by_task_id(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, task_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            query_params['taskId'] = task_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/tbs/api/getBindingCidByTaskId', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取webhook出口IP列表
    # Doc: https://open.teambition.com/docs/apis/63ec5732ccca5b002ad4052a
    # 模块: webhook > 获取webhook出口IP列表
    # 请求头: Authorization, required=True, type=string
    def get_egress_ips(self, *, authorization=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v1/webhooks/ips', merged_headers, merged_query, merged_body, timeout)

    # 接口: 消费者服务启动并开始监听上报
    # Doc: https://open.teambition.com/docs/apis/65a0ba1865a529002b97eefa
    # 模块: webhook > 消费者服务启动并开始监听上报
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Path 参数: appId, required=True, type=string
    def restart_webhook_listen(self, *, app_id, authorization=None, x_tenant_type=None, x_tenant_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if app_id is None:
            raise ApiError(None, 'missing_app_id')
        if app_id is not None:
            path_params['appId'] = app_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v1/apps/{appId}/listen', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索企业工作流
    # Doc: https://open.teambition.com/docs/apis/6593c8ee912d20d3b5cd6bc6
    # 模块: 工作流节点 > 搜索企业工作流
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: q, required=False, type=string; tfIds, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def search_org_task_flows_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, q=None, tf_ids=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if q is not None:
            query_params['q'] = q
        if tf_ids is not None:
            query_params['tfIds'] = tf_ids
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/organization/taskflow/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目工作流状态
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a003
    # 模块: 工作流节点 > 创建项目工作流状态
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_taskflow_status_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/taskflowstatus/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目工作流状态
    # Doc: https://open.teambition.com/docs/apis/6437eaa1912d20d3b5685875
    # 模块: 工作流节点 > 删除项目工作流状态
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; tfsId, required=True, type=string
    # Query 参数: archiveWhenImplemented, required=False, type=boolean
    def delete_task_flow_status_v3(self, *, project_id, tfs_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, archive_when_implemented=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if tfs_id is None:
            raise ApiError(None, 'missing_tfs_id')
        if tfs_id is not None:
            path_params['tfsId'] = tfs_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if archive_when_implemented is not None:
            query_params['archiveWhenImplemented'] = archive_when_implemented
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/taskflowstatus/{tfsId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 列出项目工作流状态流转执行角色列表
    # Doc: https://open.teambition.com/docs/apis/6363bcfb912d20d3b56fb176
    # 模块: 工作流节点 > 列出项目工作流状态流转执行角色列表
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; tfsId, required=True, type=string
    def list_status_executors_v3(self, *, project_id, tfs_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if tfs_id is None:
            raise ApiError(None, 'missing_tfs_id')
        if tfs_id is not None:
            path_params['tfsId'] = tfs_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/taskflowstatus/{tfsId}/executor/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目工作流状态流转角色列表
    # Doc: https://open.teambition.com/docs/apis/6363bcfb912d20d3b56fb1ac
    # 模块: 工作流节点 > 更新项目工作流状态流转角色列表
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; tfsId, required=True, type=string
    def update_status_executors_v3(self, *, project_id, tfs_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if tfs_id is None:
            raise ApiError(None, 'missing_tfs_id')
        if tfs_id is not None:
            path_params['tfsId'] = tfs_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/taskflowstatus/{tfsId}/executor/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目工作流状态
    # Doc: https://open.teambition.com/docs/apis/6437eaa1912d20d3b56858e6
    # 模块: 工作流节点 > 更新项目工作流状态
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; tfsId, required=True, type=string
    def update_task_flow_status_type_v3(self, *, project_id, tfs_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if tfs_id is None:
            raise ApiError(None, 'missing_tfs_id')
        if tfs_id is not None:
            path_params['tfsId'] = tfs_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/taskflowstatus/{tfsId}/kind', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目工作流状态位置
    # Doc: https://open.teambition.com/docs/apis/6437eaa1912d20d3b5685947
    # 模块: 工作流节点 > 更新项目工作流状态位置
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; tfsId, required=True, type=string
    def move_task_flow_status_v3(self, *, project_id, tfs_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if tfs_id is None:
            raise ApiError(None, 'missing_tfs_id')
        if tfs_id is not None:
            path_params['tfsId'] = tfs_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/taskflowstatus/{tfsId}/move', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目工作流状态名字
    # Doc: https://open.teambition.com/docs/apis/6437eaa1912d20d3b56859a4
    # 模块: 工作流节点 > 更新项目工作流状态名字
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; tfsId, required=True, type=string
    def update_task_flow_status_name_v3(self, *, project_id, tfs_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if tfs_id is None:
            raise ApiError(None, 'missing_tfs_id')
        if tfs_id is not None:
            path_params['tfsId'] = tfs_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/taskflowstatus/{tfsId}/name', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目工作流状态流转列表
    # Doc: https://open.teambition.com/docs/apis/6437eaa1912d20d3b5685a00
    # 模块: 工作流节点 > 更新项目工作流状态流转列表
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; tfsId, required=True, type=string
    def update_task_flow_reject_status_v3(self, *, project_id, tfs_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if tfs_id is None:
            raise ApiError(None, 'missing_tfs_id')
        if tfs_id is not None:
            path_params['tfsId'] = tfs_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/taskflowstatus/{tfsId}/rejectstatus', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索项目工作流状态
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a142
    # 模块: 工作流节点 > 搜索项目工作流状态
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: q, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string; tfIds, required=False, type=string; tfsIds, required=False, type=string
    def search_taskflow_statuses_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, q=None, page_size=None, page_token=None, tf_ids=None, tfs_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if q is not None:
            query_params['q'] = q
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if tf_ids is not None:
            query_params['tfIds'] = tf_ids
        if tfs_ids is not None:
            query_params['tfsIds'] = tfs_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/taskflowstatus/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 列出项目工作流状态流转校验列表
    # Doc: https://open.teambition.com/docs/apis/6363bcfb912d20d3b56fb20e
    # 模块: 工作流节点 > 列出项目工作流状态流转校验列表
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; tfsId, required=True, type=string
    def list_status_validators_v3(self, *, project_id, tfs_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if tfs_id is None:
            raise ApiError(None, 'missing_tfs_id')
        if tfs_id is not None:
            path_params['tfsId'] = tfs_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/taskflowstatus/{tfsId}/validator/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目工作流状态流转校验列表
    # Doc: https://open.teambition.com/docs/apis/6363bcfb912d20d3b56fb244
    # 模块: 工作流节点 > 更新项目工作流状态流转校验列表
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; tfsId, required=True, type=string
    def update_status_validators_v3(self, *, project_id, tfs_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if tfs_id is None:
            raise ApiError(None, 'missing_tfs_id')
        if tfs_id is not None:
            path_params['tfsId'] = tfs_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/taskflowstatus/{tfsId}/validator/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索项目工作流节点
    # Doc: https://open.teambition.com/docs/apis/682c1944912d20d3b5a299b2
    # 模块: 工作流节点 > 搜索项目工作流节点
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: taskflowId, required=False, type=string; q, required=False, type=string; nodeIds, required=False, type=string; pageSize, required=False, type=number; pageToken, required=False, type=string
    def search_taskflow_nodes(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, taskflow_id=None, q=None, node_ids=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if taskflow_id is not None:
            query_params['taskflowId'] = taskflow_id
        if q is not None:
            query_params['q'] = q
        if node_ids is not None:
            query_params['nodeIds'] = node_ids
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/taskflow/node/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新流水线源平台
    # Doc: https://open.teambition.com/docs/apis/63f822db4493a7002b2b384f
    # 模块: 持续集成 > 更新流水线源平台
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=False, type=string; X-Tenant-Type, required=False, type=string
    # Path 参数: platformId, required=True, type=string
    def update_pipeline_platform(self, *, platform_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if platform_id is None:
            raise ApiError(None, 'missing_platform_id')
        if platform_id is not None:
            path_params['platformId'] = platform_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/open/v1/pipeline/platforms/{platformId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 根据名称查询流水线源平台
    # Doc: https://open.teambition.com/docs/apis/63f826f54493a7002b2b459e
    # 模块: 持续集成 > 根据名称查询流水线源平台
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=False, type=string; X-Tenant-Type, required=False, type=string
    # Query 参数: name, required=True, type=string
    def get_pipeline_platform(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, name, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if name is None:
            raise ApiError(None, 'missing_name')
        if name is not None:
            query_params['name'] = name
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/open/v1/pipeline/platforms/getByName', merged_headers, merged_query, merged_body, timeout)

    # 接口: 同步流水线构建参数信息
    # Doc: https://open.teambition.com/docs/apis/63f865b05e4331002ae92888
    # 模块: 持续集成 > 同步流水线构建参数信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=False, type=string; X-Tenant-Type, required=False, type=string
    # Path 参数: platformId, required=True, type=string; pipelineId, required=True, type=string
    def update_pipeline_params(self, *, platform_id, pipeline_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if platform_id is None:
            raise ApiError(None, 'missing_platform_id')
        if platform_id is not None:
            path_params['platformId'] = platform_id
        if pipeline_id is None:
            raise ApiError(None, 'missing_pipeline_id')
        if pipeline_id is not None:
            path_params['pipelineId'] = pipeline_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/open/v1/pipeline/platforms/{platformId}/pipelines/{pipelineId}/buildParams', merged_headers, merged_query, merged_body, timeout)

    # 接口: 根据code查询流水线
    # Doc: https://open.teambition.com/docs/apis/63f868a65e4331002ae93af8
    # 模块: 持续集成 > 根据code查询流水线
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=False, type=string; X-Tenant-Type, required=False, type=string
    # Path 参数: platformId, required=True, type=string
    # Query 参数: code, required=True, type=string
    def get_pipeline(self, *, platform_id, authorization=None, x_tenant_id=None, x_tenant_type=None, code, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if platform_id is None:
            raise ApiError(None, 'missing_platform_id')
        if platform_id is not None:
            path_params['platformId'] = platform_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if code is None:
            raise ApiError(None, 'missing_code')
        if code is not None:
            query_params['code'] = code
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/open/v1/pipeline/platforms/{platformId}/pipelines/getByCode', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询流水线源平台
    # Doc: https://open.teambition.com/docs/apis/642697f07a073e002ba6f4b9
    # 模块: 持续集成 > 查询流水线源平台
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=False, type=string; X-Tenant-Type, required=False, type=string
    def get_platforms(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/open/v1/pipeline/platforms', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建流水线源平台
    # Doc: https://open.teambition.com/docs/apis/642699d77a073e002ba6fa26
    # 模块: 持续集成 > 创建流水线源平台
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_platform(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/open/v1/pipeline/platforms', merged_headers, merged_query, merged_body, timeout)

    # 接口: 同步流水线信息
    # Doc: https://open.teambition.com/docs/apis/64269bdd7a073e002ba6fdf0
    # 模块: 持续集成 > 同步流水线信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=False, type=string; X-Tenant-Type, required=False, type=string
    # Path 参数: platformId, required=True, type=string
    # Query 参数: platformId, required=True, type=string
    def sync_pipelines(self, *, platform_id, authorization=None, x_tenant_id=None, x_tenant_type=None, platform_id_2, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if platform_id is None:
            raise ApiError(None, 'missing_platform_id')
        if platform_id is not None:
            path_params['platformId'] = platform_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if platform_id_2 is None:
            raise ApiError(None, 'missing_platform_id_2')
        if platform_id_2 is not None:
            query_params['platformId'] = platform_id_2
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/open/v1/pipeline/platforms/{platformId}/pipelines', merged_headers, merged_query, merged_body, timeout)

    # 接口: 同步构建信息
    # Doc: https://open.teambition.com/docs/apis/64269d517a073e002ba703e2
    # 模块: 持续集成 > 同步构建信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=False, type=string; X-Tenant-Type, required=False, type=string
    # Path 参数: platformId, required=True, type=string; pipelineId, required=True, type=string
    def sync_builds(self, *, platform_id, pipeline_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if platform_id is None:
            raise ApiError(None, 'missing_platform_id')
        if platform_id is not None:
            path_params['platformId'] = platform_id
        if pipeline_id is None:
            raise ApiError(None, 'missing_pipeline_id')
        if pipeline_id is not None:
            path_params['pipelineId'] = pipeline_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/open/v1/pipeline/platforms/{platformId}/pipelines/{pipelineId}/builds', merged_headers, merged_query, merged_body, timeout)

    # 接口: 从现有文件资源创建 fileToken，可用于创建其他文件资源
    # Doc: https://open.teambition.com/docs/apis/65810e45912d20d3b5887d1b
    # 模块: 文件系统 > 从现有文件资源创建 fileToken，可用于创建其他文件资源
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def get_file_token(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/file/file-token', merged_headers, merged_query, merged_body, timeout)

    # 接口: 根据 resourceId 批量获取文件详情
    # Doc: https://open.teambition.com/docs/apis/65b20e66912d20d3b5781196
    # 模块: 文件系统 > 根据 resourceId 批量获取文件详情
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def batch_get_file_details(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/soa/file/query/by-resource-ids', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建文件上传凭证
    # Doc: https://open.teambition.com/docs/apis/64114f70912d20d3b56e0c59
    # 模块: 文件系统 > 创建文件上传凭证
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_upload_token_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/awos/upload-token', merged_headers, merged_query, merged_body, timeout)

    # 接口: 移动文件夹
    # Doc: https://open.teambition.com/docs/apis/64db2903912d20d3b5bb00c9
    # 模块: 文件库 > 移动文件夹
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: collectionId, required=True, type=string
    def move_folder_v3(self, *, collection_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if collection_id is None:
            raise ApiError(None, 'missing_collection_id')
        if collection_id is not None:
            path_params['collectionId'] = collection_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v3/collection/{collectionId}/parent', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新文件夹标题
    # Doc: https://open.teambition.com/docs/apis/64db2903912d20d3b5bb0173
    # 模块: 文件库 > 更新文件夹标题
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: collectionId, required=True, type=string
    def update_folder_title_v3(self, *, collection_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if collection_id is None:
            raise ApiError(None, 'missing_collection_id')
        if collection_id is not None:
            path_params['collectionId'] = collection_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v3/collection/{collectionId}/title/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新文件标题
    # Doc: https://open.teambition.com/docs/apis/64db2930912d20d3b5bb7d17
    # 模块: 文件库 > 更新文件标题
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: workId, required=True, type=string
    def update_file_name_v3(self, *, work_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if work_id is None:
            raise ApiError(None, 'missing_work_id')
        if work_id is not None:
            path_params['workId'] = work_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v3/work/{workId}/name/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 项目内移动文件
    # Doc: https://open.teambition.com/docs/apis/64db2930912d20d3b5bb7d96
    # 模块: 文件库 > 项目内移动文件
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: workId, required=True, type=string
    def move_file_v3(self, *, work_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if work_id is None:
            raise ApiError(None, 'missing_work_id')
        if work_id is not None:
            path_params['workId'] = work_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v3/work/{workId}/parent', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新文件版本
    # Doc: https://open.teambition.com/docs/apis/64db2930912d20d3b5bb7e0e
    # 模块: 文件库 > 更新文件版本
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: workId, required=True, type=string
    def update_file_version_v3(self, *, work_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if work_id is None:
            raise ApiError(None, 'missing_work_id')
        if work_id is not None:
            path_params['workId'] = work_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v3/work/{workId}/version', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建文件夹
    # Doc: https://open.teambition.com/docs/apis/64db2903912d20d3b5bb0034
    # 模块: 文件库 > 创建文件夹
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_folder_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v3/collection/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建文件库文件
    # Doc: https://open.teambition.com/docs/apis/6411504e912d20d3b56ec570
    # 模块: 文件库 > 创建文件库文件
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_file_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/work/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新文件夹可见性
    # Doc: https://open.teambition.com/docs/apis/676bb6ff912d20d3b56b8d0f
    # 模块: 文件库 > 更新文件夹可见性
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: collectionId, required=True, type=string
    def update_folder_visibility(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, collection_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if collection_id is None:
            raise ApiError(None, 'missing_collection_id')
        if collection_id is not None:
            query_params['collectionId'] = collection_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/collection/visible/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 文件夹移入回收站
    # Doc: https://open.teambition.com/docs/apis/688c2ab4912d20d3b5bd71b3
    # 模块: 文件库 > 文件夹移入回收站
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: collectionId, required=True, type=string
    def post_v3_collection_archive(self, *, collection_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if collection_id is None:
            raise ApiError(None, 'missing_collection_id')
        if collection_id is not None:
            path_params['collectionId'] = collection_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v3/collection/{collectionId}/archive', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除文件夹
    # Doc: https://open.teambition.com/docs/apis/688c2ab4912d20d3b5bd7239
    # 模块: 文件库 > 删除文件夹
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: collectionId, required=True, type=string
    def post_v3_collection_delete(self, *, collection_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if collection_id is None:
            raise ApiError(None, 'missing_collection_id')
        if collection_id is not None:
            path_params['collectionId'] = collection_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v3/collection/{collectionId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取文件夹详情
    # Doc: https://open.teambition.com/docs/apis/64db2903912d20d3b5bb021f
    # 模块: 文件库 > 获取文件夹详情
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: collectionIds, required=True, type=string
    def get_folder_detail_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, collection_ids, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if collection_ids is None:
            raise ApiError(None, 'missing_collection_ids')
        if collection_ids is not None:
            query_params['collectionIds'] = collection_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v3/collection/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 文件移入回收站
    # Doc: https://open.teambition.com/docs/apis/688c2ab5912d20d3b5bd737c
    # 模块: 文件库 > 文件移入回收站
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: workId, required=True, type=string
    def post_v3_work_archive(self, *, work_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if work_id is None:
            raise ApiError(None, 'missing_work_id')
        if work_id is not None:
            path_params['workId'] = work_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/soa/v3/work/{workId}/archive', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建文件评论
    # Doc: https://open.teambition.com/docs/apis/688c2ab5912d20d3b5bd73de
    # 模块: 文件库 > 创建文件评论
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def post_v3_work_comment(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/soa/v3/work/{workId}/comment', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除文件
    # Doc: https://open.teambition.com/docs/apis/688c2ab5912d20d3b5bd7465
    # 模块: 文件库 > 删除文件
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def post_v3_work_delete(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/soa/v3/work/{workId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 修改文件参与者
    # Doc: https://open.teambition.com/docs/apis/688c2ab5912d20d3b5bd74bf
    # 模块: 文件库 > 修改文件参与者
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: workId, required=True, type=string
    def post_v3_work_involvemember_update(self, *, work_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if work_id is None:
            raise ApiError(None, 'missing_work_id')
        if work_id is not None:
            path_params['workId'] = work_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v3/work/{workId}/involveMember/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 设置文件主版本
    # Doc: https://open.teambition.com/docs/apis/688c2ab5912d20d3b5bd751d
    # 模块: 文件库 > 设置文件主版本
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: workId, required=True, type=string
    def post_v3_work_main_set(self, *, work_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if work_id is None:
            raise ApiError(None, 'missing_work_id')
        if work_id is not None:
            path_params['workId'] = work_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/soa/v3/work/{workId}/main-version/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目文件详情
    # Doc: https://open.teambition.com/docs/apis/64db2921912d20d3b5bb5250
    # 模块: 文件库 > 获取项目文件详情
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: workIds, required=True, type=string; needSign, required=False, type=boolean
    def get_file_detail_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, work_ids, need_sign=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if work_ids is None:
            raise ApiError(None, 'missing_work_ids')
        if work_ids is not None:
            query_params['workIds'] = work_ids
        if need_sign is not None:
            query_params['needSign'] = need_sign
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v3/work/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 修改文件可见性
    # Doc: https://open.teambition.com/docs/apis/688c2ab5912d20d3b5bd7652
    # 模块: 文件库 > 修改文件可见性
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: workId, required=True, type=string
    def post_v3_work_visible_update(self, *, work_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if work_id is None:
            raise ApiError(None, 'missing_work_id')
        if work_id is not None:
            path_params['workId'] = work_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v3/work/{workId}/visible/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取文件列表
    # Doc: https://open.teambition.com/docs/apis/6411504e912d20d3b56ec5ff
    # 模块: 文件库 > 获取文件列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: parentId, required=False, type=string; displayPrefixPath, required=False, type=boolean; projectId, required=True, type=string; includeArchived, required=False, type=boolean; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def list_files_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, parent_id=None, display_prefix_path=None, project_id, include_archived=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if parent_id is not None:
            query_params['parentId'] = parent_id
        if display_prefix_path is not None:
            query_params['displayPrefixPath'] = display_prefix_path
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            query_params['projectId'] = project_id
        if include_archived is not None:
            query_params['includeArchived'] = include_archived
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/work/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 深度搜索项目内的文件和文件夹
    # Doc: https://open.teambition.com/docs/apis/68510bf3912d20d3b5cd319e
    # 模块: 文件库 > 深度搜索项目内的文件和文件夹
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: projectId, required=True, type=string; q, required=False, type=string; includeArchived, required=False, type=boolean; onlyWorks, required=False, type=boolean; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def search_files_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id, q=None, include_archived=None, only_works=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            query_params['projectId'] = project_id
        if q is not None:
            query_params['q'] = q
        if include_archived is not None:
            query_params['includeArchived'] = include_archived
        if only_works is not None:
            query_params['onlyWorks'] = only_works
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/work/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取文件动态
    # Doc: https://open.teambition.com/docs/apis/688c2ab5912d20d3b5bd730f
    # 模块: 文件库 > 获取文件动态
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: workId, required=True, type=string
    # Query 参数: pageSize, required=False, type=string; pageToken, required=False, type=string
    def get_v3_work_activity_query(self, *, work_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if work_id is None:
            raise ApiError(None, 'missing_work_id')
        if work_id is not None:
            path_params['workId'] = work_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v3/work/{workId}/activity/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取文件所有版本
    # Doc: https://open.teambition.com/docs/apis/688c2ab5912d20d3b5bd75f9
    # 模块: 文件库 > 获取文件所有版本
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: workId, required=True, type=string
    # Query 参数: needSign, required=False, type=boolean
    def get_v3_work_version_query(self, *, work_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, need_sign=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if work_id is None:
            raise ApiError(None, 'missing_work_id')
        if work_id is not None:
            path_params['workId'] = work_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if need_sign is not None:
            query_params['needSign'] = need_sign
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v3/work/{workId}/version/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目下甘特图基线
    # Doc: https://open.teambition.com/docs/apis/6424f885912d20d3b50b759b
    # 模块: 甘特图 > 获取项目下甘特图基线
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: projectId, required=True, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def get_baselines_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            query_params['projectId'] = project_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/gantt/baselines', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目下甘特图基线
    # Doc: https://open.teambition.com/docs/apis/66d98080253a3f2062f9b838
    # 模块: 甘特图 > 更新项目下甘特图基线
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def update_baseline(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/gantt/baseline', merged_headers, merged_query, merged_body, timeout)

    # 接口: 项目下创建甘特图基线
    # Doc: https://open.teambition.com/docs/apis/66b4ae32912d20d3b58405f5
    # 模块: 甘特图 > 项目下创建甘特图基线
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_baseline(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/gantt/baseline/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取甘特图基线下的任务
    # Doc: https://open.teambition.com/docs/apis/6424f857912d20d3b50b048a
    # 模块: 甘特图 > 获取甘特图基线下的任务
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: baselineId, required=True, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def get_baseline_tasks_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, baseline_id, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if baseline_id is None:
            raise ApiError(None, 'missing_baseline_id')
        if baseline_id is not None:
            query_params['baselineId'] = baseline_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/gantt/baseline-tasks', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目工作流
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49ef9
    # 模块: 工作流 > 创建项目工作流
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_taskflow_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/taskflow/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目工作流
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49f36
    # 模块: 工作流 > 删除项目工作流
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; taskflowId, required=True, type=string
    def delete_taskflow_v3(self, *, project_id, taskflow_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if taskflow_id is None:
            raise ApiError(None, 'missing_taskflow_id')
        if taskflow_id is not None:
            path_params['taskflowId'] = taskflow_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/taskflow/{taskflowId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目工作流
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49f80
    # 模块: 工作流 > 更新项目工作流
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; taskflowId, required=True, type=string
    def update_taskflow_name_v3(self, *, project_id, taskflow_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if taskflow_id is None:
            raise ApiError(None, 'missing_taskflow_id')
        if taskflow_id is not None:
            path_params['taskflowId'] = taskflow_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/project/{projectId}/taskflow/{taskflowId}/name', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索项目工作流
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a49fc3
    # 模块: 工作流 > 搜索项目工作流
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: q, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string; tfIds, required=False, type=string
    def search_taskflows_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, q=None, page_size=None, page_token=None, tf_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if q is not None:
            query_params['q'] = q
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if tf_ids is not None:
            query_params['tfIds'] = tf_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/taskflow/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 搜索企业工作流状态
    # Doc: https://open.teambition.com/docs/apis/6593c8ee912d20d3b5cd6c75
    # 模块: 工作流状态 > 搜索企业工作流状态
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: tfIds, required=True, type=string; q, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def search_org_task_flow_statuses_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, tf_ids, q=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if tf_ids is None:
            raise ApiError(None, 'missing_tf_ids')
        if tf_ids is not None:
            query_params['tfIds'] = tf_ids
        if q is not None:
            query_params['q'] = q
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/organization/tfs/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 批量查询用例分组
    # Doc: https://open.teambition.com/docs/apis/67bbec67912d20d3b55c8242
    # 模块: 测试用例 > 批量查询用例分组
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-operator-Id, required=True, type=string
    def query_test_groups_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v1/group/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建测试用例
    # Doc: https://open.teambition.com/docs/apis/67bbe1a8912d20d3b545c0c6
    # 模块: 测试用例 > 创建测试用例
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-operator-Id, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_test_case_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v1/project/{projectId}/testcase/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询测试用例列表
    # Doc: https://open.teambition.com/docs/apis/67bbe1a8912d20d3b545c11e
    # 模块: 测试用例 > 查询测试用例列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: testplanId, required=False, type=string; groupId, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string; keyword, required=False, type=string; testcaseIds, required=False, type=string
    def query_test_cases_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, testplan_id=None, group_id=None, page_size=None, page_token=None, keyword=None, testcase_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if testplan_id is not None:
            query_params['testplanId'] = testplan_id
        if group_id is not None:
            query_params['groupId'] = group_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if keyword is not None:
            query_params['keyword'] = keyword
        if testcase_ids is not None:
            query_params['testcaseIds'] = testcase_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v3/project/{projectId}/testcase/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目用例库
    # Doc: https://open.teambition.com/docs/apis/67bbe1a8912d20d3b545c179
    # 模块: 测试用例 > 查询项目用例库
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-operator-Id, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def get_project_test_hub_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v1/project/{projectId}/testhub', merged_headers, merged_query, merged_body, timeout)

    # 接口: 规划测试用例
    # Doc: https://open.teambition.com/docs/apis/67bbe1a8912d20d3b545c236
    # 模块: 测试用例 > 规划测试用例
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-operator-Id, required=True, type=string
    # Path 参数: projectId, required=True, type=string; testplanId, required=True, type=string
    def plan_test_case_v3(self, *, project_id, testplan_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if testplan_id is None:
            raise ApiError(None, 'missing_testplan_id')
        if testplan_id is not None:
            path_params['testplanId'] = testplan_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v1/projects/{projectId}/testplans/{testplanId}/planning', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新测试用例状态
    # Doc: https://open.teambition.com/docs/apis/67bbe1a8912d20d3b545c29a
    # 模块: 测试用例 > 更新测试用例状态
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-operator-Id, required=True, type=string
    # Path 参数: projectId, required=True, type=string; testplanId, required=True, type=string; id, required=True, type=string
    def update_test_case_flow_status_v3(self, *, project_id, testplan_id, id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if testplan_id is None:
            raise ApiError(None, 'missing_testplan_id')
        if testplan_id is not None:
            path_params['testplanId'] = testplan_id
        if id is None:
            raise ApiError(None, 'missing_id')
        if id is not None:
            path_params['id'] = id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/v1/projects/{projectId}/testplans/{testplanId}/testcases/{id}/flowStatusId', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询企业用例库列表
    # Doc: https://open.teambition.com/docs/apis/67bbe1a8912d20d3b545c2fa
    # 模块: 测试用例 > 查询企业用例库列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-operator-Id, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=string
    def query_org_test_hubs_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-operator-Id'] = x_operator_id
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v1/testhub/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 批量获取测试用例与归属分组的对应关系
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a1b6
    # 模块: 测试用例 > 批量获取测试用例与归属分组的对应关系
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: testcaseIds, required=True, type=string
    def get_test_case_group_mappings(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, testcase_ids, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if testcase_ids is None:
            raise ApiError(None, 'missing_testcase_ids')
        if testcase_ids is not None:
            query_params['testcaseIds'] = testcase_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/testcase/commongroup-mapping', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目级测试用例分组
    # Doc: https://open.teambition.com/docs/apis/6321c6d1912d20d3b5a4a1f2
    # 模块: 测试用例 > 更新项目级测试用例分组
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; testcaseId, required=True, type=string
    def update_test_case_group(self, *, project_id, testcase_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if testcase_id is None:
            raise ApiError(None, 'missing_testcase_id')
        if testcase_id is not None:
            path_params['testcaseId'] = testcase_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/testcase/{testcaseId}/commongroup', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建企业用例库
    # Doc: https://open.teambition.com/docs/apis/68638b618657139bff388232
    # 模块: 测试用例 > 创建企业用例库
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    def create_org_test_hub_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v1/testhub/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建企业用例分组
    # Doc: https://open.teambition.com/docs/apis/686392fb8657139bff38ab97
    # 模块: 测试用例 > 创建企业用例分组
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: testhubId, required=True, type=string
    def create_org_test_group_v3(self, *, testhub_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if testhub_id is None:
            raise ApiError(None, 'missing_testhub_id')
        if testhub_id is not None:
            path_params['testhubId'] = testhub_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v1/testhubs/{testhubId}/groups', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建基础用例
    # Doc: https://open.teambition.com/docs/apis/6863a3028657139bff39892a
    # 模块: 测试用例 > 创建基础用例
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: testhubId, required=True, type=string
    def create_org_user_case_v3(self, *, testhub_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if testhub_id is None:
            raise ApiError(None, 'missing_testhub_id')
        if testhub_id is not None:
            path_params['testhubId'] = testhub_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/v1/testhubs/{testhubId}/usercases', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询企业用例库用例列表V2
    # Doc: https://open.teambition.com/docs/apis/67bbe1a8912d20d3b545c355
    # 模块: 测试用例 > 查询企业用例库用例列表V2
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-operator-Id, required=False, type=string
    # Path 参数: testhubId, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=string; keyword, required=False, type=string
    def query_org_user_cases_v3(self, *, testhub_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, page_size=None, page_token=None, keyword=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if testhub_id is None:
            raise ApiError(None, 'missing_testhub_id')
        if testhub_id is not None:
            path_params['testhubId'] = testhub_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-operator-Id'] = x_operator_id
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if keyword is not None:
            query_params['keyword'] = keyword
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v1/testhubs/{testhubId}/usercase/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目用例库用例列表
    # Doc: https://open.teambition.com/docs/apis/67bbe1a8912d20d3b545c1d3
    # 模块: 测试用例 > 查询项目用例库用例列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-operator-Id, required=False, type=string
    # Path 参数: projectId, required=True, type=string; testhubId, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=string; keyword, required=False, type=string
    def query_project_test_hub_cases_v3(self, *, project_id, testhub_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, page_size=None, page_token=None, keyword=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if testhub_id is None:
            raise ApiError(None, 'missing_testhub_id')
        if testhub_id is not None:
            path_params['testhubId'] = testhub_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-operator-Id'] = x_operator_id
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if keyword is not None:
            query_params['keyword'] = keyword
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v1/projects/{projectId}/testhubs/{testhubId}/usercase/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目用例库用例分组列表
    # Doc: https://open.teambition.com/docs/apis/68d238c392244c2db33e8da0
    # 模块: 测试用例 > 查询项目用例库用例分组列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=False, type=string
    # Path 参数: projectId, required=True, type=string; testhubId, required=True, type=string
    # Query 参数: parentId, required=False, type=string; pageSize, required=False, type=string; pageToken, required=False, type=string
    def query_project_testhub_groups_v3(self, *, project_id, testhub_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, parent_id=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if testhub_id is None:
            raise ApiError(None, 'missing_testhub_id')
        if testhub_id is not None:
            path_params['testhubId'] = testhub_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        if parent_id is not None:
            query_params['parentId'] = parent_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v2/projects/{projectId}/testhubs/{testhubId}/groups', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询企业用例库用例分组列表
    # Doc: https://open.teambition.com/docs/apis/68d23ccc8aed1da5f56ffecc
    # 模块: 测试用例 > 查询企业用例库用例分组列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=False, type=string
    # Path 参数: testhubId, required=True, type=string
    # Query 参数: parentId, required=False, type=string; pageSize, required=False, type=string; pageToken, required=False, type=string
    def query_testhub_groups_v3(self, *, testhub_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, parent_id=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if testhub_id is None:
            raise ApiError(None, 'missing_testhub_id')
        if testhub_id is not None:
            path_params['testhubId'] = testhub_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        if parent_id is not None:
            query_params['parentId'] = parent_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v2/testhubs/{testhubId}/groups', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目内测试工作流状态列表
    # Doc: https://open.teambition.com/docs/apis/68d39c1b8aed1da5f5705237
    # 模块: 测试用例 > 查询项目内测试工作流状态列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=False, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=integer
    def query_project_test_case_flow_status_v3(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v1/projects/{projectId}/testcase/flowstatuses', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询执行用例/基础用例关联内容
    # Doc: https://open.teambition.com/docs/apis/68d3aaec8aed1da5f570689f
    # 模块: 测试用例 > 查询执行用例/基础用例关联内容
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=False, type=string
    # Path 参数: id, required=True, type=string
    # Query 参数: hubId, required=False, type=string; projectId, required=False, type=string; parentType, required=False, type=string
    def query_test_case_link_objects_v3(self, *, id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, hub_id=None, project_id=None, parent_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if id is None:
            raise ApiError(None, 'missing_id')
        if id is not None:
            path_params['id'] = id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        if hub_id is not None:
            query_params['hubId'] = hub_id
        if project_id is not None:
            query_params['projectId'] = project_id
        if parent_type is not None:
            query_params['parentType'] = parent_type
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/v1/testcase/{id}/objectLinks', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询测试计划分组
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a8bf
    # 模块: 测试计划 > 查询测试计划分组
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: commongroupIds, required=True, type=string
    def query_test_plan_groups(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, commongroup_ids, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if commongroup_ids is None:
            raise ApiError(None, 'missing_commongroup_ids')
        if commongroup_ids is not None:
            query_params['commongroupIds'] = commongroup_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/commongroup/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取测试计划分组列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a8f1
    # 模块: 测试计划 > 获取测试计划分组列表
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; testplanId, required=True, type=string
    def list_test_plan_groups(self, *, project_id, testplan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if testplan_id is None:
            raise ApiError(None, 'missing_testplan_id')
        if testplan_id is not None:
            path_params['testplanId'] = testplan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/testplan/{testplanId}/commongroup', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询测试计划
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a96a
    # 模块: 测试计划 > 查询测试计划
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: testplanIds, required=True, type=string
    def query_test_plans(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, testplan_ids, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if testplan_ids is None:
            raise ApiError(None, 'missing_testplan_ids')
        if testplan_ids is not None:
            query_params['testplanIds'] = testplan_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/testplan/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取测试计划
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a996
    # 模块: 测试计划 > 获取测试计划
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=string
    def list_test_plans(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/testplan', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建测试计划分组
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a886
    # 模块: 测试计划 > 创建测试计划分组
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string; testplanId, required=True, type=string
    def create_test_plan_group(self, *, project_id, testplan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        if testplan_id is None:
            raise ApiError(None, 'missing_testplan_id')
        if testplan_id is not None:
            path_params['testplanId'] = testplan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/testplan/{testplanId}/commongroup/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建测试计划
    # Doc: https://open.teambition.com/docs/apis/6321c6d2912d20d3b5a4a92e
    # 模块: 测试计划 > 创建测试计划
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_test_plan(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/testplan/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询企业优先级
    # Doc: https://open.teambition.com/docs/apis/6321c6d0912d20d3b5a4961c
    # 模块: 优先级 > 查询企业优先级
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: organizationId, required=False, type=string
    def list_priorities_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, organization_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if organization_id is not None:
            query_params['organizationId'] = organization_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/priorities', merged_headers, merged_query, merged_body, timeout)

    # 接口: 触发自动化自定义事件
    # Doc: https://open.teambition.com/docs/apis/6527b37e912d20d3b57881d3
    # 模块: 自动化 > 触发自动化自定义事件
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def trigger_custom_event(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/custom-event/trigger', merged_headers, merged_query, merged_body, timeout)

    # 接口: 绑定已有知识库
    # Doc: https://open.teambition.com/docs/apis/65af6cec2442f01adbdedec9
    # 模块: 钉钉文档 > 绑定已有知识库
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; x-operator-id, required=True, type=string
    def bind_project_workspace(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/tbs/api/workspace/bind-project', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取绑定知识库信息
    # Doc: https://open.teambition.com/docs/apis/66b9c71e68fd651bec0a05d3
    # 模块: 钉钉文档 > 获取绑定知识库信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-operator-id, required=True, type=string
    # Query 参数: projectId, required=True, type=string
    def get_workspace_info(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, project_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-operator-id'] = x_operator_id
        query_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            query_params['projectId'] = project_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/tbs/api/workspace/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 通过钉钉审批实例ID反查对应任务IDs
    # Doc: https://open.teambition.com/docs/apis/64f5d782a96085002bab6976
    # 模块: 审批 > 通过钉钉审批实例ID反查对应任务IDs
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: instanceId, required=True, type=string
    def get_task_ids_by_approve_id(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, instance_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if instance_id is None:
            raise ApiError(None, 'missing_instance_id')
        if instance_id is not None:
            query_params['instanceId'] = instance_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/tbs/api/getTaskIdsByApproveInstanceId', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目集
    # Doc: https://open.teambition.com/docs/apis/64e810ff912d20d3b58fa614
    # 模块: 项目集 > 创建项目集
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_program_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/program/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目集
    # Doc: https://open.teambition.com/docs/apis/64e810ff912d20d3b58fa695
    # 模块: 项目集 > 删除项目集
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    def delete_program_v3(self, *, program_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/program/{programId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目集信息
    # Doc: https://open.teambition.com/docs/apis/68d8933e92244c2db32beebe
    # 模块: 项目集 > 更新项目集信息
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    def post_v3_program_update(self, *, program_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/program/{programId}/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目集
    # Doc: https://open.teambition.com/docs/apis/6501ad17912d20d3b5086630
    # 模块: 项目集 > 查询项目集
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: programIds, required=False, type=string; parentId, required=False, type=string; virtualProjectIds, required=False, type=string; q, required=False, type=string; orderBy, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def get_programs_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, program_ids=None, parent_id=None, virtual_project_ids=None, q=None, order_by=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if program_ids is not None:
            query_params['programIds'] = program_ids
        if parent_id is not None:
            query_params['parentId'] = parent_id
        if virtual_project_ids is not None:
            query_params['virtualProjectIds'] = virtual_project_ids
        if q is not None:
            query_params['q'] = q
        if order_by is not None:
            query_params['orderBy'] = order_by
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/program/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 批量添加项目到项目集
    # Doc: https://open.teambition.com/docs/apis/64e810ff912d20d3b58fa74a
    # 模块: 项目集项目 > 批量添加项目到项目集
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    def add_program_projects_v3(self, *, program_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/program/{programId}/project/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目集内的项目
    # Doc: https://open.teambition.com/docs/apis/64e810ff912d20d3b58fa7d3
    # 模块: 项目集项目 > 删除项目集内的项目
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string; projectId, required=True, type=string
    def remove_program_project_v3(self, *, program_id, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/program/{programId}/project/{projectId}/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目集内项目
    # Doc: https://open.teambition.com/docs/apis/64e810ff912d20d3b58fa85c
    # 模块: 项目集项目 > 查询项目集内项目
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=string; withSubPrograms, required=False, type=boolean; tql, required=False, type=string
    def list_program_projects_v3(self, *, program_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, page_size=None, page_token=None, with_sub_programs=None, tql=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        if with_sub_programs is not None:
            query_params['withSubPrograms'] = with_sub_programs
        if tql is not None:
            query_params['tql'] = tql
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/program/{programId}/projects', merged_headers, merged_query, merged_body, timeout)

    # 接口: 批量添加成员到项目集
    # Doc: https://open.teambition.com/docs/apis/66693d96912d20d3b5ee560b
    # 模块: 项目集成员 > 批量添加成员到项目集
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    def add_program_members_v3(self, *, program_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/program/{programId}/member/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 批量删除项目集内的成员
    # Doc: https://open.teambition.com/docs/apis/66693d96912d20d3b5ee56af
    # 模块: 项目集成员 > 批量删除项目集内的成员
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    def remove_program_members_v3(self, *, program_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/program/{programId}/member/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目集内成员
    # Doc: https://open.teambition.com/docs/apis/66693d96912d20d3b5ee5737
    # 模块: 项目集成员 > 查询项目集内成员
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    # Query 参数: userIds, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def list_program_members_v3(self, *, program_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, user_ids=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if user_ids is not None:
            query_params['userIds'] = user_ids
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/program/{programId}/member', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目集状态
    # Doc: https://open.teambition.com/docs/apis/66e00a72912d20d3b5a15688
    # 模块: 项目集概览 > 创建项目集状态
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    def create_program_status_v3(self, *, program_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/program/{programId}/status/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目集概览自定义字段值
    # Doc: https://open.teambition.com/docs/apis/66e00a72912d20d3b5a1572b
    # 模块: 项目集概览 > 更新项目集概览自定义字段值
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    def create_program_status_custom_field_v3(self, *, program_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/program/{programId}/status/customfield/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目集概览自定义字段
    # Doc: https://open.teambition.com/docs/apis/66e00a72912d20d3b5a1578a
    # 模块: 项目集概览 > 删除项目集概览自定义字段
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    def delete_program_status_custom_field_v3(self, *, program_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/program/{programId}/status/customfield/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目集概览自定义字段列表
    # Doc: https://open.teambition.com/docs/apis/66e00a72912d20d3b5a157f5
    # 模块: 项目集概览 > 查询项目集概览自定义字段列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=string
    def list_program_status_custom_fields_v3(self, *, program_id, authorization=None, x_tenant_id=None, x_tenant_type=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/program/{programId}/status/customfield/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目集状态
    # Doc: https://open.teambition.com/docs/apis/66e00a72912d20d3b5a15875
    # 模块: 项目集概览 > 删除项目集状态
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    def delete_program_status_v3(self, *, program_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/program/{programId}/status/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目集状态和状态历史
    # Doc: https://open.teambition.com/docs/apis/66e00a73912d20d3b5a158dd
    # 模块: 项目集概览 > 查询项目集状态和状态历史
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: programId, required=True, type=string
    # Query 参数: pageToken, required=False, type=string; pageSize, required=False, type=integer; renderHtml, required=False, type=boolean; htmlExpireSeconds, required=False, type=integer
    def list_program_statuses_v3(self, *, program_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, page_token=None, page_size=None, render_html=None, html_expire_seconds=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if program_id is None:
            raise ApiError(None, 'missing_program_id')
        if program_id is not None:
            path_params['programId'] = program_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        if render_html is not None:
            query_params['renderHtml'] = render_html
        if html_expire_seconds is not None:
            query_params['htmlExpireSeconds'] = html_expire_seconds
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/program/{programId}/status/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建用户星标项目
    # Doc: https://open.teambition.com/docs/apis/66e00a73912d20d3b5a159e2
    # 模块: 星标项目 > 创建用户星标项目
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def star_project(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/star/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询用户星标项目
    # Doc: https://open.teambition.com/docs/apis/66e00a73912d20d3b5a15a91
    # 模块: 星标项目 > 查询用户星标项目
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: pageSize, required=False, type=integer; pageToken, required=False, type=string
    def list_starred_projects(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/star/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建计划审批信息
    # Doc: https://open.teambition.com/docs/apis/67f36da38657139bff2bdd65
    # 模块: 计划管理 > 创建计划审批信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    def create_plan_approval_v3(self, *, project_plan_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/plans/{projectPlanId}/approve', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新计划审批信息
    # Doc: https://open.teambition.com/docs/apis/67f36f5e8657139bff2be59c
    # 模块: 计划管理 > 更新计划审批信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    def update_plan_approval_v3(self, *, project_plan_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/plans/{projectPlanId}/approve', merged_headers, merged_query, merged_body, timeout)

    # 接口: 配置计划自定义状态
    # Doc: https://open.teambition.com/docs/apis/67dd2d338657139bff29c843
    # 模块: 计划管理 > 配置计划自定义状态
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    def update_plan_custom_status_v3(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/plans/{projectPlanId}/customStatus', merged_headers, merged_query, merged_body, timeout)

    # 接口: 修改计划成员角色
    # Doc: https://open.teambition.com/docs/apis/67e24a3e38cb5ab7af0b344c
    # 模块: 计划管理 > 修改计划成员角色
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    def update_plan_member_role_v3(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/plans/{projectPlanId}/members', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询计划成员角色
    # Doc: https://open.teambition.com/docs/apis/684a3a42912d20d3b5bcea9f
    # 模块: 计划管理 > 查询计划成员角色
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    # Query 参数: role, required=False, type=string
    def list_plan_member_roles_v3(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, role=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if role is not None:
            query_params['role'] = role
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/plans/{projectPlanId}/members', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询计划状态信息
    # Doc: https://open.teambition.com/docs/apis/67dd0bd08657139bff298e21
    # 模块: 计划管理 > 查询计划状态信息
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    def get_plan_status_v3(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/plans/{projectPlanId}/status-info', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询计划版本列表
    # Doc: https://open.teambition.com/docs/apis/684a341d912d20d3b5aff931
    # 模块: 计划管理 > 查询计划版本列表
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    # Query 参数: isIncludeDraftVersion, required=False, type=boolean; isIncludeRealVersion, required=False, type=boolean; isIncludeInitVersion, required=False, type=boolean
    def list_plan_versions_v3(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, is_include_draft_version=None, is_include_real_version=None, is_include_init_version=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if is_include_draft_version is not None:
            query_params['isIncludeDraftVersion'] = is_include_draft_version
        if is_include_real_version is not None:
            query_params['isIncludeRealVersion'] = is_include_real_version
        if is_include_init_version is not None:
            query_params['isIncludeInitVersion'] = is_include_init_version
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/soa/plans/{projectPlanId}/version/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建计划
    # Doc: https://open.teambition.com/docs/apis/68be726f92244c2db30f7ba7
    # 模块: 计划管理 > 创建计划
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def post_v3_projectplan_project_plans(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/project/{projectId}/plans', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询计划自定义字段
    # Doc: https://open.teambition.com/docs/apis/68c2287392244c2db315f81a
    # 模块: 计划管理 > 查询计划自定义字段
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    # Query 参数: customfieldId, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def get_v3_projectplan_scenariofield_list(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, customfield_id=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if customfield_id is not None:
            query_params['customfieldId'] = customfield_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/soa/plans/{projectPlanId}/scenariofields', merged_headers, merged_query, merged_body, timeout)

    # 接口: 关联计划自定义字段
    # Doc: https://open.teambition.com/docs/apis/68c2281392244c2db3132177
    # 模块: 计划管理 > 关联计划自定义字段
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    def post_v3_projectplan_scenariofield_update(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/soa/plans/{projectPlanId}/scenariofields', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除计划字段配置
    # Doc: https://open.teambition.com/docs/apis/68c2280892244c2db312d350
    # 模块: 计划管理 > 删除计划字段配置
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string; scenariofieldId, required=True, type=string
    def delete_v3_projectplan_scenariofield_delete(self, *, project_plan_id, scenariofield_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        if scenariofield_id is None:
            raise ApiError(None, 'missing_scenariofield_id')
        if scenariofield_id is not None:
            path_params['scenariofieldId'] = scenariofield_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/soa/plans/{projectPlanId}/scenariofields/{scenariofieldId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新字段值
    # Doc: https://open.teambition.com/docs/apis/68c2282492244c2db313aa44
    # 模块: 计划管理 > 更新字段值
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string; scenariofieldId, required=True, type=string
    def put_v3_projectplan_scenariofield_value_update(self, *, project_plan_id, scenariofield_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        if scenariofield_id is None:
            raise ApiError(None, 'missing_scenariofield_id')
        if scenariofield_id is not None:
            path_params['scenariofieldId'] = scenariofield_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/soa/plans/{projectPlanId}/scenariofields/{scenariofieldId}/fieldValue', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取字段值
    # Doc: https://open.teambition.com/docs/apis/68c2281892244c2db3134763
    # 模块: 计划管理 > 获取字段值
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    # Query 参数: scenariofieldId, required=False, type=string; labels, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def get_v3_projectplan_scenariofield_value_list(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, scenariofield_id=None, labels=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if scenariofield_id is not None:
            query_params['scenariofieldId'] = scenariofield_id
        if labels is not None:
            query_params['labels'] = labels
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/soa/plans/{projectPlanId}/scenariofieldValues', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取当前计划可设置加锁/解锁的动作
    # Doc: https://open.teambition.com/docs/apis/68c8d1bb92244c2db3644e90
    # 模块: 计划管理 > 获取当前计划可设置加锁/解锁的动作
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    def get_v3_projectplan_operable_access_policy_list(self, *, project_plan_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/plans/{projectPlanId}/operable-access-policy/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询计划
    # Doc: https://open.teambition.com/docs/apis/67dab418a30a3554a5fa69a2
    # 模块: 计划管理 > 查询计划
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    def get_plan_v3(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/plans/{projectPlanId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目级计划自定义状态配置
    # Doc: https://open.teambition.com/docs/apis/67dd27bc8657139bff29b100
    # 模块: 计划管理 > 获取项目级计划自定义状态配置
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def get_project_plan_status_setting_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/projects/{projectId}/planCustomStatusSetting', merged_headers, merged_query, merged_body, timeout)

    # 接口: 配置项目级计划自定义状态信息
    # Doc: https://open.teambition.com/docs/apis/67dd2f378657139bff29cf9c
    # 模块: 计划管理 > 配置项目级计划自定义状态信息
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def create_project_plan_status_setting_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/projects/{projectId}/planCustomStatusSetting', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更改计划状态(发布/变更/取消变更)
    # Doc: https://open.teambition.com/docs/apis/67f36bbb8657139bff2bd260
    # 模块: 计划管理 > 更改计划状态(发布/变更/取消变更)
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string; event, required=True, type=string
    def execute_plan_event_v3(self, *, project_plan_id, event, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        if event is None:
            raise ApiError(None, 'missing_event')
        if event is not None:
            path_params['event'] = event
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/plans/{projectPlanId}/execute/{event}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新计划发布规则
    # Doc: https://open.teambition.com/docs/apis/68d23a7392244c2db34a925b
    # 模块: 计划管理 > 更新计划发布规则
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    def post_v3_projectplan_change_rule_update(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/plans/{projectPlanId}/changeRule/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询用户可见的计划列表
    # Doc: https://open.teambition.com/docs/apis/682464b6912d20d3b5175b79
    # 模块: 计划管理 > 查询用户可见的计划列表
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: ids, required=False, type=string; pageToken, required=False, type=string; pageSize, required=False, type=string; queryAllLevels, required=False, type=boolean; parentId, required=False, type=string
    def list_visible_plans_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, ids=None, page_token=None, page_size=None, query_all_levels=None, parent_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if ids is not None:
            query_params['ids'] = ids
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        if query_all_levels is not None:
            query_params['queryAllLevels'] = query_all_levels
        if parent_id is not None:
            query_params['parentId'] = parent_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/plan/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取计划任务列表
    # Doc: https://open.teambition.com/docs/apis/682d4da6912d20d3b5bc4684
    # 模块: 计划任务 > 获取计划任务列表
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    # Query 参数: filter, required=False, type=string; pageToken, required=False, type=string; pageSize, required=False, type=number; disableDefaultSort, required=False, type=boolean; includesArchived, required=False, type=boolean; skipSort, required=False, type=boolean; checkInvisible, required=False, type=boolean; myVisible, required=False, type=boolean; listChangeTasks, required=False, type=boolean
    def list_project_plan_tasks_legacy_v3(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, filter=None, page_token=None, page_size=None, disable_default_sort=None, includes_archived=None, skip_sort=None, check_invisible=None, my_visible=None, list_change_tasks=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if filter is not None:
            query_params['filter'] = filter
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        if disable_default_sort is not None:
            query_params['disableDefaultSort'] = disable_default_sort
        if includes_archived is not None:
            query_params['includesArchived'] = includes_archived
        if skip_sort is not None:
            query_params['skipSort'] = skip_sort
        if check_invisible is not None:
            query_params['checkInvisible'] = check_invisible
        if my_visible is not None:
            query_params['myVisible'] = my_visible
        if list_change_tasks is not None:
            query_params['listChangeTasks'] = list_change_tasks
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/plans/{projectPlanId}/tasks', merged_headers, merged_query, merged_body, timeout)

    # 接口: 通过TQL搜索项目计划任务
    # Doc: https://open.teambition.com/docs/apis/6822be41912d20d3b528f442
    # 模块: 计划任务 > 通过TQL搜索项目计划任务
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: tql, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def search_project_plan_tasks_v3(self, *, project_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, tql=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if tql is not None:
            query_params['tql'] = tql
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/soa/project/{projectId}/plan-task-search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取计划任务的子任务
    # Doc: https://open.teambition.com/docs/apis/68ba4c2292244c2db3c17acf
    # 模块: 计划任务 > 获取计划任务的子任务
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string; taskId, required=True, type=string
    # Query 参数: pageToken, required=False, type=string; pageSize, required=False, type=number; hasSubtask, required=False, type=boolean; queryAllLevels, required=False, type=boolean
    def get_v3_projectplan_task_plans_tasks_subtasks(self, *, project_plan_id, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, page_token=None, page_size=None, has_subtask=None, query_all_levels=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        if has_subtask is not None:
            query_params['hasSubtask'] = has_subtask
        if query_all_levels is not None:
            query_params['queryAllLevels'] = query_all_levels
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/plans/{projectPlanId}/tasks/{taskId}/subtasks', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建计划任务
    # Doc: https://open.teambition.com/docs/apis/68ba4c2392244c2db3c17e08
    # 模块: 计划任务 > 创建计划任务
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    def post_v3_projectplan_task_plans_tasks(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/plans/{projectPlanId}/tasks', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除计划任务
    # Doc: https://open.teambition.com/docs/apis/68ba4c2392244c2db3c17f56
    # 模块: 计划任务 > 删除计划任务
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string; taskId, required=True, type=string
    def post_v3_projectplan_task_plans_tasks_archive(self, *, project_plan_id, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/plans/{projectPlanId}/tasks/{taskId}/archive', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新计划任务执行者
    # Doc: https://open.teambition.com/docs/apis/68ba4c2392244c2db3c1800c
    # 模块: 计划任务 > 更新计划任务执行者
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string; taskId, required=True, type=string
    def put_v3_projectplan_task_plans_tasks_executorid(self, *, project_plan_id, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/plans/{projectPlanId}/tasks/{taskId}/executorId', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新计划任务（标题、开始时间、截止时间）
    # Doc: https://open.teambition.com/docs/apis/683570b6912d20d3b5f3e246
    # 模块: 计划任务 > 更新计划任务（标题、开始时间、截止时间）
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string; taskId, required=True, type=string
    def update_project_plan_task_v3(self, *, project_plan_id, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/plans/{projectPlanId}/tasks/{taskId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新计划任务加锁/解锁动作
    # Doc: https://open.teambition.com/docs/apis/68c8cfb292244c2db3555244
    # 模块: 计划任务 > 更新计划任务加锁/解锁动作
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string; taskId, required=True, type=string
    def post_v3_projectplan_task_access_policy_update(self, *, project_plan_id, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/plans/{projectPlanId}/tasks/{taskId}/access-policy/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取当前计划任务可设置加锁/解锁的动作
    # Doc: https://open.teambition.com/docs/apis/68c8cfba92244c2db3558f77
    # 模块: 计划任务 > 获取当前计划任务可设置加锁/解锁的动作
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string; taskId, required=True, type=string
    def get_v3_projectplan_task_operable_access_policy_list(self, *, project_plan_id, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/plans/{projectPlanId}/tasks/{taskId}/operable-access-policy/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 将项目任务加入到计划
    # Doc: https://open.teambition.com/docs/apis/68ba4c2292244c2db3c17b69
    # 模块: 计划任务 > 将项目任务加入到计划
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectPlanId, required=True, type=string
    def post_v3_projectplan_task_plans_addexisttasks(self, *, project_plan_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_plan_id is None:
            raise ApiError(None, 'missing_project_plan_id')
        if project_plan_id is not None:
            path_params['projectPlanId'] = project_plan_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/plans/{projectPlanId}/addExistTasks', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建表单记录
    # Doc: https://open.teambition.com/docs/apis/680b630d912d20d3b51dcf46
    # 模块: 表单 > 创建表单记录
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def create_form_record_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/form/record/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新表单字段值
    # Doc: https://open.teambition.com/docs/apis/680b630e912d20d3b51dd01c
    # 模块: 表单 > 更新表单字段值
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: recordId, required=True, type=string
    def update_form_record_field_v3(self, *, record_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if record_id is None:
            raise ApiError(None, 'missing_record_id')
        if record_id is not None:
            path_params['recordId'] = record_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/form/form-record/{recordId}/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 根据项目ID获取表单空间或根据表单空间ID获取项目ID
    # Doc: https://open.teambition.com/docs/apis/680b630e912d20d3b51dd06d
    # 模块: 表单 > 根据项目ID获取表单空间或根据表单空间ID获取项目ID
    # 请求头: X-Operator-Id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: projectIds, required=False, type=string; formProjectIds, required=False, type=string
    def get_form_project_space_link_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_ids=None, form_project_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_ids is not None:
            query_params['projectIds'] = project_ids
        if form_project_ids is not None:
            query_params['formProjectIds'] = form_project_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/form/project/link', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取表单空间节点列表
    # Doc: https://open.teambition.com/docs/apis/680b630e912d20d3b51dd0c4
    # 模块: 表单 > 获取表单空间节点列表
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: formProjectId, required=True, type=string; nodeIds, required=False, type=string
    def list_all_form_space_nodes_v3(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, form_project_id, node_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if form_project_id is None:
            raise ApiError(None, 'missing_form_project_id')
        if form_project_id is not None:
            query_params['formProjectId'] = form_project_id
        if node_ids is not None:
            query_params['nodeIds'] = node_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/form/node/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取表单记录流程节点信息
    # Doc: https://open.teambition.com/docs/apis/6808506d912d20d3b5bfe326
    # 模块: 表单 > 获取表单记录流程节点信息
    # 请求头: x-operator-id, required=False, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: recordId, required=True, type=string
    # Query 参数: nodeIds, required=False, type=string
    def search_form_record_process_nodes_v3(self, *, record_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, node_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if record_id is None:
            raise ApiError(None, 'missing_record_id')
        if record_id is not None:
            path_params['recordId'] = record_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if node_ids is not None:
            query_params['nodeIds'] = node_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/form/record/{recordId}/process/instance/node/search', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务节点
    # Doc: https://open.teambition.com/docs/apis/68b6854a92244c2db3867000
    # 模块: 任务节点 > 更新任务节点
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def put_v3_task_node_update(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/node/update', merged_headers, merged_query, merged_body, timeout)

    # 接口: 完成任务节点
    # Doc: https://open.teambition.com/docs/apis/68b6854a92244c2db3866dcb
    # 模块: 任务节点 > 完成任务节点
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def put_v3_task_node_complete(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/node/done', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取任务节点列表
    # Doc: https://open.teambition.com/docs/apis/68b6854a92244c2db3866eb5
    # 模块: 任务节点 > 获取任务节点列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def put_v3_task_node_list(self, *, task_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/task/{taskId}/node/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 回滚任务节点
    # Doc: https://open.teambition.com/docs/apis/68b6854a92244c2db3866f5e
    # 模块: 任务节点 > 回滚任务节点
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def put_v3_task_node_rollback(self, *, task_id, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/node/redo', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取收藏夹关联的主体ID
    # Doc: https://open.teambition.com/docs/apis/68da36dd92244c2db35778a9
    # 模块: 收藏 > 获取收藏夹关联的主体ID
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: refType, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def get_v3_favorite_list(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, ref_type=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if ref_type is not None:
            query_params['refType'] = ref_type
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/favorite/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 移除收藏
    # Doc: https://open.teambition.com/docs/apis/6900b6bd92244c2db3163b18
    # 模块: 收藏 > 移除收藏
    # 请求头: x-operator-id, required=True, type=string; Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: refId, required=False, type=string; refType, required=False, type=string
    def post_v3_favorite_remove(self, *, x_operator_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, ref_id=None, ref_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if x_operator_id is not None:
            header_params['x-operator-id'] = x_operator_id
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if ref_id is not None:
            query_params['refId'] = ref_id
        if ref_type is not None:
            query_params['refType'] = ref_type
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/favorite/remove', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取企业审计日志
    # Doc: https://open.teambition.com/docs/apis/6620e7e6912d20d3b551cda8
    # 模块: 审计日志 > 获取企业审计日志
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: language, required=False, type=string; actionTypes, required=False, type=string; actions, required=False, type=string; userIds, required=False, type=string; startTime, required=False, type=string; endTime, required=False, type=string; pageToken, required=False, type=string; limit, required=False, type=integer
    def get_audit_logs(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, language=None, action_types=None, actions=None, user_ids=None, start_time=None, end_time=None, page_token=None, limit=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if language is not None:
            query_params['language'] = language
        if action_types is not None:
            query_params['actionTypes'] = action_types
        if actions is not None:
            query_params['actions'] = actions
        if user_ids is not None:
            query_params['userIds'] = user_ids
        if start_time is not None:
            query_params['startTime'] = start_time
        if end_time is not None:
            query_params['endTime'] = end_time
        if page_token is not None:
            query_params['pageToken'] = page_token
        if limit is not None:
            query_params['limit'] = limit
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/organization-admin/api/soa/audit-log/list', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建项目
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4aac7
    # 模块: 历史版本（不推荐） > 项目 > 创建项目
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-Id, required=True, type=string
    def create_project(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/projects/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4ab31
    # 模块: 历史版本（不推荐） > 项目 > 更新项目
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def update_project(self, *, project_id, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/v1/projects/{projectId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目详情
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4ab7a
    # 模块: 历史版本（不推荐） > 项目 > 查询项目详情
    # 请求头: Authorization, required=False, type=string; X-Tenant-Id, required=False, type=string; X-Tenant-Type, required=False, type=string
    # Path 参数: projectId, required=False, type=string
    # Query 参数: projectId, required=True, type=string
    def get_project(self, *, project_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id_2, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id_2 is None:
            raise ApiError(None, 'missing_project_id_2')
        if project_id_2 is not None:
            query_params['projectId'] = project_id_2
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v1/projects/{projectId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4abaf
    # 模块: 历史版本（不推荐） > 项目 > 查询项目
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def query_projects(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v1/projects:query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4abe8
    # 模块: 历史版本（不推荐） > 项目 > 删除项目
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    def delete_project(self, *, project_id, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/v1/projects/{projectId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目成员
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4ac64
    # 模块: 历史版本（不推荐） > 项目 > 获取项目成员
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: projectId, required=True, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def list_project_members(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id_2, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id_2 is None:
            raise ApiError(None, 'missing_project_id_2')
        if project_id_2 is not None:
            query_params['projectId'] = project_id_2
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v1/projects/{projectId}/members:query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除项目成员
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4ac8f
    # 模块: 历史版本（不推荐） > 项目 > 删除项目成员
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: projectId, required=False, type=string
    def delete_project_member(self, *, project_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/soa/legacy-tbs-core/v3/project/{projectId}/member/delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 检查用户是否为项目的成员
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4acbe
    # 模块: 历史版本（不推荐） > 项目 > 检查用户是否为项目的成员
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=False, type=string
    # Query 参数: projectId, required=False, type=string; userId, required=False, type=string
    def check_member_exists(self, *, project_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id_2=None, user_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id_2 is not None:
            query_params['projectId'] = project_id_2
        if user_id is not None:
            query_params['userId'] = user_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v1/projects/{projectId}/members:exists', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新项目成员的角色
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4aced
    # 模块: 历史版本（不推荐） > 项目 > 更新项目成员的角色
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: projectId, required=False, type=string
    def update_member_role(self, *, project_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/v1/projects/{projectId}/members', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目设置
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4ad64
    # 模块: 历史版本（不推荐） > 项目 > 获取项目设置
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: keys, required=True, type=string
    def get_preference(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, keys, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if keys is None:
            raise ApiError(None, 'missing_keys')
        if keys is not None:
            query_params['keys'] = keys
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/preference', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目任务
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4af27
    # 模块: 历史版本（不推荐） > 项目 > 查询项目任务
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=False, type=string
    # Path 参数: projectId, required=True, type=string
    # Query 参数: q, required=False, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer
    def query_project_tasks(self, *, project_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, q=None, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            path_params['projectId'] = project_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        if q is not None:
            query_params['q'] = q
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/project/{projectId}/task/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务v2(项目任务)
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4ae64
    # 模块: 历史版本（不推荐） > 任务 > 创建任务v2(项目任务)
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=True, type=string
    def create_task_v2(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/task/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询任务（v2）
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4ae9e
    # 模块: 历史版本（不推荐） > 任务 > 查询任务（v2）
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def get_task_v2(self, *, task_id, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/task/{taskId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务内容
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4aeca
    # 模块: 历史版本（不推荐） > 任务 > 更新任务内容
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_content_v2(self, *, task_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/content', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务参与者
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4aef7
    # 模块: 历史版本（不推荐） > 任务 > 更新任务参与者
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def update_task_members(self, *, task_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/api/soa/task/{taskId}/involveMembers', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4af63
    # 模块: 历史版本（不推荐） > 任务 > 创建任务
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=True, type=string
    def create_task(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/soa/legacy-tbs-core/v3/tasks', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4afa1
    # 模块: 历史版本（不推荐） > 任务 > 更新任务
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=True, type=string
    # Path 参数: taskId, required=False, type=string
    def update_task(self, *, task_id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/v2/tasks/{taskId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询任务
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4afe8
    # 模块: 历史版本（不推荐） > 任务 > 查询任务
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=True, type=string
    # Query 参数: taskId, required=False, type=string; parentTaskId, required=False, type=string; userId, required=True, type=string; condition, required=False, type=string; organizationId, required=False, type=string; isDone, required=False, type=boolean; projectId, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def query_task(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, task_id=None, parent_task_id=None, user_id, condition=None, organization_id=None, is_done=None, project_id=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        if task_id is not None:
            query_params['taskId'] = task_id
        if parent_task_id is not None:
            query_params['parentTaskId'] = parent_task_id
        if user_id is None:
            raise ApiError(None, 'missing_user_id')
        if user_id is not None:
            query_params['userId'] = user_id
        if condition is not None:
            query_params['condition'] = condition
        if organization_id is not None:
            query_params['organizationId'] = organization_id
        if is_done is not None:
            query_params['isDone'] = is_done
        if project_id is not None:
            query_params['projectId'] = project_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v2/tasks/me:created', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取任务详情
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4b016
    # 模块: 历史版本（不推荐） > 任务 > 获取任务详情
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    # Query 参数: taskId, required=True, type=string
    def get_task(self, *, task_id, authorization=None, x_tenant_id=None, x_tenant_type=None, task_id_2, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if task_id_2 is None:
            raise ApiError(None, 'missing_task_id_2')
        if task_id_2 is not None:
            query_params['taskId'] = task_id_2
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v2/tasks/{taskId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询子任务
    # Doc: https://open.teambition.com/docs/apis/6321c6d3912d20d3b5a4b044
    # 模块: 历史版本（不推荐） > 任务 > 查询子任务
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: taskId, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def list_sub_tasks(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, task_id=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if task_id is not None:
            query_params['taskId'] = task_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/tasks:query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除任务
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b081
    # 模块: 历史版本（不推荐） > 任务 > 删除任务
    # 请求头: Authorization, required=False, type=string; X-Tenant-Id, required=False, type=string; X-Tenant-Type, required=False, type=string; X-Operator-Id, required=False, type=string
    def delete_tasks(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/tasks:delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: TQL查询任务
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b0b0
    # 模块: 历史版本（不推荐） > 任务 > TQL查询任务
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    def search_by_tql(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/tasks/tqlquery', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b0df
    # 模块: 历史版本（不推荐） > 任务 > 创建任务列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=False, type=string
    def create_task_list(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/stages', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询任务列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b111
    # 模块: 历史版本（不推荐） > 任务 > 查询任务列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: tasklistId, required=False, type=string; projectId, required=False, type=string; taskgroupId, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def query_task_list(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, tasklist_id=None, project_id=None, taskgroup_id=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if tasklist_id is not None:
            query_params['tasklistId'] = tasklist_id
        if project_id is not None:
            query_params['projectId'] = project_id
        if taskgroup_id is not None:
            query_params['taskgroupId'] = taskgroup_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/stages:query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取任务列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b13c
    # 模块: 历史版本（不推荐） > 任务 > 获取任务列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: stageId, required=True, type=string
    # Query 参数: tasklistId, required=True, type=string
    def get_task_list(self, *, stage_id, authorization=None, x_tenant_id=None, x_tenant_type=None, tasklist_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if stage_id is None:
            raise ApiError(None, 'missing_stage_id')
        if stage_id is not None:
            path_params['stageId'] = stage_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if tasklist_id is None:
            raise ApiError(None, 'missing_tasklist_id')
        if tasklist_id is not None:
            query_params['tasklistId'] = tasklist_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v2/stages/{stageId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b169
    # 模块: 历史版本（不推荐） > 任务 > 更新任务列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=False, type=string
    # Path 参数: stageId, required=True, type=string
    def update_task_list(self, *, stage_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if stage_id is None:
            raise ApiError(None, 'missing_stage_id')
        if stage_id is not None:
            path_params['stageId'] = stage_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/v2/stages/{stageId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除任务列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b199
    # 模块: 历史版本（不推荐） > 任务 > 删除任务列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=False, type=string
    # Path 参数: stageId, required=True, type=string
    # Query 参数: tasklistId, required=True, type=string
    def delete_task_list(self, *, stage_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, tasklist_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if stage_id is None:
            raise ApiError(None, 'missing_stage_id')
        if stage_id is not None:
            path_params['stageId'] = stage_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        if tasklist_id is None:
            raise ApiError(None, 'missing_tasklist_id')
        if tasklist_id is not None:
            query_params['tasklistId'] = tasklist_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/v2/stages/{stageId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务分组
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b1c6
    # 模块: 历史版本（不推荐） > 任务 > 创建任务分组
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=False, type=string
    def create_task_group(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/tasklists:batchCreate', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新任务分组
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b1f1
    # 模块: 历史版本（不推荐） > 任务 > 更新任务分组
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=False, type=string
    # Path 参数: tasklistId, required=True, type=string
    def update_task_group(self, *, tasklist_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if tasklist_id is None:
            raise ApiError(None, 'missing_tasklist_id')
        if tasklist_id is not None:
            path_params['tasklistId'] = tasklist_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/v2/tasklists/{tasklistId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取任务分组
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b223
    # 模块: 历史版本（不推荐） > 任务 > 获取任务分组
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: tasklistId, required=True, type=string
    # Query 参数: taskgroupId, required=True, type=string
    def get_task_group(self, *, tasklist_id, authorization=None, x_tenant_id=None, x_tenant_type=None, taskgroup_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if tasklist_id is None:
            raise ApiError(None, 'missing_tasklist_id')
        if tasklist_id is not None:
            path_params['tasklistId'] = tasklist_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if taskgroup_id is None:
            raise ApiError(None, 'missing_taskgroup_id')
        if taskgroup_id is not None:
            query_params['taskgroupId'] = taskgroup_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v2/tasklists/{tasklistId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询任务分组
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b250
    # 模块: 历史版本（不推荐） > 任务 > 查询任务分组
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: taskgroupId, required=False, type=string; projectId, required=False, type=string; pageSize, required=False, type=integer; pageToken, required=False, type=string
    def query_task_groups(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, taskgroup_id=None, project_id=None, page_size=None, page_token=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if taskgroup_id is not None:
            query_params['taskgroupId'] = taskgroup_id
        if project_id is not None:
            query_params['projectId'] = project_id
        if page_size is not None:
            query_params['pageSize'] = page_size
        if page_token is not None:
            query_params['pageToken'] = page_token
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/tasklists:query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除任务分组
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b27f
    # 模块: 历史版本（不推荐） > 任务 > 删除任务分组
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: tasklistId, required=True, type=string
    # Query 参数: taskgroupId, required=True, type=string
    def delete_task_group(self, *, tasklist_id, authorization=None, x_tenant_id=None, x_tenant_type=None, taskgroup_id, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if tasklist_id is None:
            raise ApiError(None, 'missing_tasklist_id')
        if tasklist_id is not None:
            path_params['tasklistId'] = tasklist_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if taskgroup_id is None:
            raise ApiError(None, 'missing_taskgroup_id')
        if taskgroup_id is not None:
            query_params['taskgroupId'] = taskgroup_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/v2/tasklists/{tasklistId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询任务类型
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b2ad
    # 模块: 历史版本（不推荐） > 任务 > 查询任务类型
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: projectId, required=True, type=string; type, required=False, type=string; objectType, required=False, type=string; name, required=False, type=string
    def query_templates(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, project_id, type=None, object_type=None, name=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if project_id is None:
            raise ApiError(None, 'missing_project_id')
        if project_id is not None:
            query_params['projectId'] = project_id
        if type is not None:
            query_params['type'] = type
        if object_type is not None:
            query_params['objectType'] = object_type
        if name is not None:
            query_params['name'] = name
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v2/scenariofieldconfigs', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取模板信息
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b30a
    # 模块: 历史版本（不推荐） > 任务 > 获取模板信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: templateId, required=True, type=string
    # Query 参数: templateId, required=True, type=string
    def get_template(self, *, template_id, authorization=None, x_tenant_id=None, x_tenant_type=None, template_id_2, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if template_id is None:
            raise ApiError(None, 'missing_template_id')
        if template_id is not None:
            path_params['templateId'] = template_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if template_id_2 is None:
            raise ApiError(None, 'missing_template_id_2')
        if template_id_2 is not None:
            query_params['templateId'] = template_id_2
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v3/scenariofieldconfigs/{templateId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 判断模板是否存在
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b337
    # 模块: 历史版本（不推荐） > 任务 > 判断模板是否存在
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: objectType, required=True, type=string; name, required=False, type=string; projectId, required=False, type=string; _boundToObjectId, required=False, type=string
    def check_template_exists(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, object_type, name=None, project_id=None, bound_to_object_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if object_type is None:
            raise ApiError(None, 'missing_object_type')
        if object_type is not None:
            query_params['objectType'] = object_type
        if name is not None:
            query_params['name'] = name
        if project_id is not None:
            query_params['projectId'] = project_id
        if bound_to_object_id is not None:
            query_params['_boundToObjectId'] = bound_to_object_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v3/scenariofieldconfigs:exists', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询工作流信息
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b3bd
    # 模块: 历史版本（不推荐） > 任务 > 查询工作流信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: id, required=False, type=string
    # Query 参数: taskflowId, required=False, type=string
    def query_taskflow(self, *, id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, taskflow_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if id is not None:
            path_params['id'] = id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if taskflow_id is not None:
            query_params['taskflowId'] = taskflow_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v1/taskflows/{id}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询任务依赖关系
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b3ec
    # 模块: 历史版本（不推荐） > 任务 > 查询任务依赖关系
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Query 参数: taskId, required=False, type=string; toId, required=False, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer
    def get_dependencies(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, task_id=None, to_id=None, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        if task_id is not None:
            query_params['taskId'] = task_id
        if to_id is not None:
            query_params['toId'] = to_id
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v1/dependencies:query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询任务关联关系
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b419
    # 模块: 历史版本（不推荐） > 任务 > 查询任务关联关系
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    def get_links(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/objectlinks:query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务关联关系
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b44a
    # 模块: 历史版本（不推荐） > 任务 > 创建任务关联关系
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-Id, required=True, type=string
    def add_links(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/objectlinks', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除任务关联关系
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b476
    # 模块: 历史版本（不推荐） > 任务 > 删除任务关联关系
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-Id, required=True, type=string
    def delete_links(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/objectlinks:delete', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务动态信息
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b4b8
    # 模块: 历史版本（不推荐） > 任务 > 创建任务动态信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=True, type=string
    # Path 参数: taskId, required=True, type=string
    def create_activity(self, *, task_id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if task_id is None:
            raise ApiError(None, 'missing_task_id')
        if task_id is not None:
            path_params['taskId'] = task_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/api/soa/task/{taskId}/activity/create', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取项目下的角色
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b4f3
    # 模块: 历史版本（不推荐） > 任务 > 获取项目下的角色
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Query 参数: orgId, required=True, type=string; pageToken, required=False, type=string; pageSize, required=False, type=integer
    def get_project_roles(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, org_id, page_token=None, page_size=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        if org_id is None:
            raise ApiError(None, 'missing_org_id')
        if org_id is not None:
            query_params['orgId'] = org_id
        if page_token is not None:
            query_params['pageToken'] = page_token
        if page_size is not None:
            query_params['pageSize'] = page_size
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/roles:query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取自定义字段
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b54b
    # 模块: 历史版本（不推荐） > 任务 > 获取自定义字段
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: id, required=False, type=string
    # Query 参数: cfId, required=False, type=string
    def get_custom_field(self, *, id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, cf_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if id is not None:
            path_params['id'] = id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if cf_id is not None:
            query_params['cfId'] = cf_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v3/customfields/{id}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询标签
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b588
    # 模块: 历史版本（不推荐） > 任务 > 查询标签
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    def query_tags(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/tags:query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建自定义字段选项
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b5c5
    # 模块: 历史版本（不推荐） > 任务 > 创建自定义字段选项
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=False, type=string
    def create_field_option(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/customfieldentities', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新自定义字段选项
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b5f6
    # 模块: 历史版本（不推荐） > 任务 > 更新自定义字段选项
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=False, type=string
    # Path 参数: id, required=True, type=string
    def update_field_option(self, *, id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if id is None:
            raise ApiError(None, 'missing_id')
        if id is not None:
            path_params['id'] = id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/v2/customfieldentities/{id}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取自定义字段选项
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b628
    # 模块: 历史版本（不推荐） > 任务 > 获取自定义字段选项
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Path 参数: id, required=False, type=string
    # Query 参数: optionId, required=False, type=string
    def get_field_option(self, *, id=None, authorization=None, x_tenant_id=None, x_tenant_type=None, option_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if id is not None:
            path_params['id'] = id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if option_id is not None:
            query_params['optionId'] = option_id
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v2/customfieldentities/{id}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询自定义字段选项
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b659
    # 模块: 历史版本（不推荐） > 任务 > 查询自定义字段选项
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def query_field_options(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v2/customfieldentities:query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除自定义字段选项
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b694
    # 模块: 历史版本（不推荐） > 任务 > 删除自定义字段选项
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-Id, required=False, type=string
    # Path 参数: id, required=True, type=string
    def delete_field_option(self, *, id, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if id is None:
            raise ApiError(None, 'missing_id')
        if id is not None:
            path_params['id'] = id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/v2/customfieldentities/{id}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建迭代
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b6d1
    # 模块: 历史版本（不推荐） > 任务 > 创建迭代
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-Id, required=True, type=string
    def create_sprint(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v1/sprints', merged_headers, merged_query, merged_body, timeout)

    # 接口: 更新迭代
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b704
    # 模块: 历史版本（不推荐） > 任务 > 更新迭代
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: sprintId, required=True, type=string
    def update_sprint(self, *, sprint_id, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if sprint_id is None:
            raise ApiError(None, 'missing_sprint_id')
        if sprint_id is not None:
            path_params['sprintId'] = sprint_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('PUT', '/v1/sprints/{sprintId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询迭代信息
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b742
    # 模块: 历史版本（不推荐） > 任务 > 查询迭代信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    def query_sprints(self, *, authorization=None, x_tenant_type=None, x_tenant_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/v1/sprints:query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取迭代信息
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b783
    # 模块: 历史版本（不推荐） > 任务 > 获取迭代信息
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string
    # Path 参数: sprintId, required=True, type=string
    # Query 参数: sprintId, required=True, type=string
    def get_sprint(self, *, sprint_id, authorization=None, x_tenant_type=None, x_tenant_id=None, sprint_id_2, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if sprint_id is None:
            raise ApiError(None, 'missing_sprint_id')
        if sprint_id is not None:
            path_params['sprintId'] = sprint_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        query_params = {}
        if sprint_id_2 is None:
            raise ApiError(None, 'missing_sprint_id_2')
        if sprint_id_2 is not None:
            query_params['sprintId'] = sprint_id_2
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/v1/sprints/{sprintId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 删除迭代
    # Doc: https://open.teambition.com/docs/apis/6321c6d4912d20d3b5a4b808
    # 模块: 历史版本（不推荐） > 任务 > 删除迭代
    # 请求头: Authorization, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Operator-Id, required=True, type=string
    # Path 参数: sprintId, required=True, type=string
    def delete_sprint(self, *, sprint_id, authorization=None, x_tenant_type=None, x_tenant_id=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        if sprint_id is None:
            raise ApiError(None, 'missing_sprint_id')
        if sprint_id is not None:
            path_params['sprintId'] = sprint_id
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_operator_id is not None:
            header_params['X-Operator-Id'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('DELETE', '/v1/sprints/{sprintId}', merged_headers, merged_query, merged_body, timeout)

    # 接口: 创建任务评论
    # Doc: https://open.teambition.com/docs/apis/6321c6d5912d20d3b5a4ba2b
    # 模块: 历史版本（不推荐） > 评论 > 创建任务评论
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string; X-Operator-ID, required=True, type=string
    def create_comment(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, x_operator_id=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        if x_operator_id is not None:
            header_params['X-Operator-ID'] = x_operator_id
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/soa/legacy-tbs-activity/v1/activities/comment', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取任务评论
    # Doc: https://open.teambition.com/docs/apis/6321c6d5912d20d3b5a4ba7c
    # 模块: 历史版本（不推荐） > 评论 > 获取任务评论
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def get_comments(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/soa/legacy-tbs-activity/v1/activities/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 获取任务动态列表
    # Doc: https://open.teambition.com/docs/apis/6321c6d5912d20d3b5a4bab6
    # 模块: 历史版本（不推荐） > 评论 > 获取任务动态列表
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    def get_activities(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('POST', '/soa/legacy-tbs-activity/v1/activities/query', merged_headers, merged_query, merged_body, timeout)

    # 接口: 查询项目集(已废弃)
    # Doc: https://open.teambition.com/docs/apis/64e810fe912d20d3b58f9ff9
    # 模块: 历史版本（不推荐） > 项目集 > 查询项目集(已废弃)
    # 请求头: Authorization, required=True, type=string; X-Tenant-Id, required=True, type=string; X-Tenant-Type, required=True, type=string
    # Query 参数: programIds, required=False, type=string
    def query_program_v3(self, *, authorization=None, x_tenant_id=None, x_tenant_type=None, program_ids=None, body=None, body_fields=None, headers=None, query=None, timeout=None):
        path_params = {}
        header_params = {}
        if authorization is not None:
            header_params['Authorization'] = authorization
        if x_tenant_id is not None:
            header_params['X-Tenant-Id'] = x_tenant_id
        if x_tenant_type is not None:
            header_params['X-Tenant-Type'] = x_tenant_type
        query_params = {}
        if program_ids is not None:
            query_params['programIds'] = program_ids
        merged_headers = self._merge_dicts(self.default_headers, headers, header_params)
        merged_query = self._merge_dicts({}, query, query_params)
        merged_body = self._merge_body(body, body_fields)
        return self._request('GET', '/api/soa/program/query', merged_headers, merged_query, merged_body, timeout)
