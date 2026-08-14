# WonderMountain Agent Skills

[![skills.sh](https://skills.sh/b/WonderMountain/agent-skills)](https://skills.sh/WonderMountain/agent-skills)

WonderMountain 团队维护的公开 Agent Skills。目标是把经过真实项目验证的工程知识、产品判断与交付流程，沉淀为可复用、可审查、可更新的团队能力。

这些 Skill 面向 Codex、Claude Code、Cursor 等兼容 Agent Skills 的工具。仓库只保存适合公开传播的通用知识，不保存客户信息、员工信息、内部系统结构、密钥、生产地址或未公开业务规则。

## 安装

查看可安装的 Skill：

```bash
npx skills@latest add WonderMountain/agent-skills --list
```

交互式安装：

```bash
npx skills@latest add WonderMountain/agent-skills
```

安装指定 Skill 到 Codex：

```bash
npx skills@latest add WonderMountain/agent-skills --skill feishu-miaoda-context --agent codex
```

## 正式 Skill

### 飞书与企业应用

- [feishu-miaoda-context](./skills/lark/feishu-miaoda-context/SKILL.md)：理解飞书妙搭与 lark-cli 的平台定位、能力边界、适用场景和专业交付方式。

## 维护原则

- 一个 Skill 只解决一类稳定问题，优先保持小而可组合。
- 明确区分用户主动调用和模型自动调用。
- 详细背景知识放在 `references/`，执行入口保持精炼。
- Skill 行为变化必须经过 Pull Request、验证和变更说明。
- “能运行”不等于“已闭环”，交付类 Skill 必须包含真实验收标准。
- 尚未成熟的 Skill 使用 `metadata.internal: true`，不得进入正式目录。

完整目标、当前成熟度和晋级条件见[《团队 Skill 治理成熟度标准》](./docs/skill-governance-maturity.md)。

## 参与贡献

请先阅读 [CONTRIBUTING.md](./CONTRIBUTING.md)。安全问题请按 [SECURITY.md](./SECURITY.md) 私下报告，不要公开提交敏感信息。

## 许可证

本仓库采用 [MIT License](./LICENSE)。
