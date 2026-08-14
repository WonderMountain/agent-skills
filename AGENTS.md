# Agent Skills 仓库规则

治理目标、成熟度分级和晋级条件以 `docs/skill-governance-maturity.md` 为共同基线。

## 仓库边界

- 本仓库公开，只允许保存可公开传播的通用知识和流程。
- 禁止写入真实凭据、令牌、私钥、员工或客户个人信息、生产拓扑、内部域名和未公开业务数据。
- 涉及 WonderMountain / Luxe 内部背景的内容应进入私有 `internal-agent-skills` 仓库。

## Skill 结构

- 正式 Skill 放在 `skills/<领域>/<skill-name>/`。
- 每个 Skill 必须包含有效的 `SKILL.md` 和 `agents/openai.yaml`。
- `SKILL.md` frontmatter 只保留 `name` 和 `description`；需要跨工具调用控制时，按目标工具的公开规范增加兼容字段，并在 Pull Request 中说明原因。
- 详细知识放进 `references/`；可重复执行且必须稳定的动作放进 `scripts/`；输出素材放进 `assets/`。
- Skill 文件夹名必须与 frontmatter 中的 `name` 一致。

## 调用方式

- 用户主动调用的 Skill 必须关闭隐式调用，并保持入口短小。
- 模型可调用的 Skill 必须在 `description` 中写清触发场景和不应触发的边界。
- 可复用能力放在模型可调用 Skill 中；用户入口通过 Skill 名称调用它，不复制逻辑。

## 生命周期

- 新 Skill 先以内部状态试用，frontmatter 设置 `metadata.internal: true`。
- 完成真实任务验证、文档审查和安全检查后，才可移除内部标记并进入 README 正式目录。
- 废弃 Skill 应先说明替代方案，再移出正式目录；不要让两个同名或职责重叠的 Skill 长期共存。

## 完成标准

- 运行 `python3 scripts/validate_skills.py`。
- 运行 `npx skills@latest add . --list`，确认所有正式 Skill 可发现且没有草稿泄漏。
- 检查 README、Skill 入口、引用文件和安装命令同步。
- 对修改过的 Skill 至少完成一次真实提示词回放；涉及写入、发布或线上系统时，验收必须在隔离环境完成。
