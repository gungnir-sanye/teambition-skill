# Teambition API Skill

本技能用于对接钉钉 Teambition 任务管理平台开放接口，提供接口索引、全量接口明细与调用脚本，便于在企业内部应用中集成任务/项目/组织等能力。

## 内容说明

- `SKILL.md`：技能入口与使用说明
- `api-index.md`：API 模块与接口名称索引
- `api-details.md`：全量接口细节（方法、路径、参数、响应结构）
- `scripts/teambition_api.py`：通用调用脚本
- `scripts/teambition_api_client.py`：全量接口客户端方法集

## 配置

若只单独发布该技能，请将配置文件放在技能目录内：`skills/teambition-api/teambition.config.json`。
在完整项目中，也可使用根目录的 `teambition.config.json`。
为避免敏感信息泄露，请不要把真实 `appId`/`appSecret` 写入技能文档。
