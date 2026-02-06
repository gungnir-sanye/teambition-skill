---
name: teambition-api
description: Teambition 开放平台 API 调用与免登流程说明，涵盖必要参数、前提条件与常见错误处理。 / Use this skill to call Teambition Open Platform APIs for app authentication, SSO login, user token exchange, and user profile retrieval.
license: Proprietary
---

# Teambition 开放平台 API 指南 / Teambition Open Platform API Guide

## 概览 / Overview

本 Skill 说明 Teambition 开放平台的核心鉴权与免登流程，适用于企业内部应用识别登录用户并调用业务 API 的场景。
This skill documents the core authentication and SSO flow for Teambition Open Platform. It is designed for enterprise internal apps that need to identify logged-in users and call business APIs.

## 导航 / Navigation

- 接口索引: `skills/teambition-api/api-index.md`
- 全量接口明细: `skills/teambition-api/api-details.md`
- 调用脚本: `skills/teambition-api/scripts/teambition_api.py`
- 全量接口客户端: `skills/teambition-api/scripts/teambition_api_client.py`

## 前提条件 / Prerequisites

- 在开放平台创建企业内部应用 / Create an internal app in Teambition Open Platform
- 获取 `appId` 与 `appSecret` / Obtain `appId` and `appSecret`
- 配置安全域名与回调地址（`redirect_uri`）/ Configure secure domains and SSO callback (`redirect_uri`)
- 为应用开通所需 API 权限 / Enable required API permissions for the app

## 快速开始 / Quick Start

配置方式（任选其一）/ Configuration (choose one):

1) 使用配置文件 / Use config file:

- 单独发布技能：`skills/teambition-api/teambition.config.json`
- 完整项目：`teambition.config.json`

2) 使用环境变量 / Use env vars:

```env
TB_APP_ID=your_app_id
TB_APP_SECRET=your_app_secret
TB_REDIRECT_URI=https://your.domain/callback
TB_STATE=optional_state
TB_TENANT_ID=your_org_id
TB_OPERATOR_ID=optional_user_id
TB_TENANT_TYPE=organization
TB_BASE_URL=https://open.teambition.com
TB_TIMEOUT=20
```

运行脚本 / Run helper script:

```bash
python skills/teambition-api/scripts/teambition_api.py app-token
python skills/teambition-api/scripts/teambition_api.py sso-url
python skills/teambition-api/scripts/teambition_api.py user-access-token --code <AUTH_CODE>
python skills/teambition-api/scripts/teambition_api.py user-info --user-access-token <USER_TOKEN>
python skills/teambition-api/scripts/teambition_api.py query-projects
python skills/teambition-api/scripts/teambition_api.py request --method GET --path /api/soa/project/query --auth
```

## 认证流程 / Authentication Flow

1. 使用 `appId` 与 `appSecret` 获取应用 Token（`appAccessToken`）。
2. 构造免登 URL 并跳转获取 `code`。
3. 使用 `code` 换取 `userAccessToken`。
4. 使用 `userAccessToken` 获取用户信息。
1. Get app access token (`appAccessToken`) using `appId` and `appSecret`.
2. Build SSO URL and redirect user to get `code`.
3. Exchange `code` for `userAccessToken`.
4. Use `userAccessToken` to fetch user profile.

## 核心 API / API Reference (Core)

### 1) 获取应用 Token / Get App Token

- 方法 / Method: `POST`
- URL: `https://open.teambition.com/api/appToken`
- 请求体 / Body:
  - `appId` (required)
  - `appSecret` (required)
- 响应 / Response:
  - `result.appToken`
  - `result.expire`
  - `code`, `errorMessage`, `requestId`

### 2) 免登授权请求 / SSO Authorization Request

- 方法 / Method: `GET`
- URL: `https://open.teambition.com/api/oauth/sso`
- 查询参数 / Query:
  - `app_id` (required)
  - `redirect_uri` (required)
  - `state` (optional)
- 响应 / Response: 302 redirect to `redirect_uri` with `code` and `state`

### 3) 获取用户 Token / Get User Access Token

- 方法 / Method: `POST`
- URL: `https://open.teambition.com/api/oauth/userAccessToken`
- 请求头 / Header:
  - `Authorization: Bearer <appAccessToken>`
- 请求体 / Body:
  - `grantType` (required): `authorization_code` or `refresh_token`
  - `code` (required if `authorization_code`)
  - `refreshToken` (required if `refresh_token`)
  - `expires` (optional, seconds)
- 响应 / Response:
  - `result.accessToken`, `result.expires`
  - `result.refreshToken`, `result.tokenType`, `result.userId`
  - `code`, `errorMessage`, `requestId`

### 4) 获取用户信息 / Get User Profile

- 方法 / Method: `POST`
- URL: `https://open.teambition.com/api/oauth/userInfo`
- 请求头 / Header:
  - `Authorization: Bearer <appAccessToken>`
- 请求体 / Body:
  - `userAccessToken` (required)
- 响应 / Response:
  - `result.userId`, `result.avatarUrl`, `result.name`, `result.title`
  - `code`, `errorMessage`, `requestId`

## 常见错误 / Common Errors

- `00004 TokenInvalid`: 检查 `appId`/`appSecret` / check `appId`/`appSecret`
- `00005 NoPermission`: 应用权限未开通 / app lacks API permission
- `10001 AccessTokenMissing`: 缺少 `Authorization` / missing `Authorization` header
- `10002 ParamError`: 参数有误 / invalid or missing parameters
- `10049 InvalidAccessToken`: Token 不合法或过期 / token invalid or expired
- `10051 TooManyRequestsError`: 频控，退避重试 / rate limit; retry with backoff
- `20000 TokenError`: Authorization 参数有误 / invalid `Authorization` value

完整错误码 / Full error list: https://open.teambition.com/docs/apis/error-code

## 安全建议 / Security Notes

- 安全保存 `appSecret`、`appAccessToken`、`refreshToken`
- 不要在客户端暴露 `appSecret`
- 使用刷新流程处理过期 Token
- Store `appSecret`, `appAccessToken`, and `refreshToken` securely
- Never expose `appSecret` to client-side code
- Rotate tokens and handle expiration with refresh flow

## 下一步 / Next Steps

- 完成鉴权后接入业务 API（项目、任务、通讯录）
- 增加重试与 requestId 日志便于排查
- 补充应用内数据流与权限范围说明
- Extend with business APIs (projects, tasks, contacts) after auth is done
- Add retry/backoff and requestId logging for diagnostics
- Document your app-specific data flows and scopes

## 参考资料 / References

- App token: https://open.teambition.com/docs/apis/6687ac14c35daba54d25e578
- SSO request: https://open.teambition.com/docs/apis/6321c6cd912d20d3b5a48785
- User access token: https://open.teambition.com/docs/apis/6321c6cd912d20d3b5a487bd
- User info: https://open.teambition.com/docs/apis/6321c6cd912d20d3b5a487e2
