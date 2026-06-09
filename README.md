# Social Media Weekly Review Skill

一个面向中文业务团队的 Codex Skill，用于本地生活商家、达人投放、抖音/小红书内容营销等场景的社媒投放复盘。

这个 Skill 的目标不是把原始表格简单总结成周报，而是把社媒数据还原成业务链路，稳定输出数据看板、内部复盘、业务洞察和下周行动清单。

## 适用场景

- 抖音、小红书、本地生活达人投放复盘
- 社媒周报、月报、项目复盘
- 达人表现分析与分层
- 内容标题、脚本方向和商品承接分析
- GMV、核销、退款、佣金等经营指标诊断
- 数据 Dashboard 和行动清单生成

## Skill 结构

```text
social-media-weekly-review/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   └── dashboard-template.html
├── references/
│   ├── diagnosis-framework.md
│   ├── field-mapping.md
│   ├── metrics.md
│   └── report-structure.md
└── scripts/
    └── analyze_social_report.py
```

## 文件说明

| 路径 | 作用 |
|---|---|
| `SKILL.md` | Skill 主说明书，定义触发场景、边界、输入、流程、框架、输出和质量标准 |
| `references/field-mapping.md` | 社媒数据字段映射，帮助 Codex 判断字段属于内容、达人、流量、成交、核销、退款、商品或门店 |
| `references/metrics.md` | 指标口径，包括 GMV、核销率、退款率、互动率、千次播放成交金额等 |
| `references/diagnosis-framework.md` | 业务诊断框架，把指标转化为经营洞察 |
| `references/report-structure.md` | 固定报告结构，包括 Dashboard、内部复盘和行动清单 |
| `assets/dashboard-template.html` | HTML Dashboard 模板 |
| `scripts/analyze_social_report.py` | 可选 CSV 基础汇总脚本 |
| `agents/openai.yaml` | Skill 展示与默认配置 |

## 六步工作流

这个 Skill 按以下六步工作：

1. **边界**：明确只做社媒投放复盘和数据诊断，不做视频生成、完整 BI 系统或无依据归因。
2. **输入**：收集原始数据、分析周期、业务目标、平台/品牌、排期表、历史模板和输出要求。
3. **流程**：数据体检、周期过滤、指标计算、漏斗还原、多维拆解、洞察生成。
4. **框架**：目标达成、漏斗损耗、达人资产、内容因子、商品门店承接、风险异常。
5. **输出**：数据看板、内部复盘文档、下周行动清单。
6. **质量**：每条 insight 必须包含发现、证据、解释、影响、建议动作和优先级。

## 示例调用

```text
请使用社媒投放复盘 Skill，分析这份飞书表格。
周期：2026-05-11 到 2026-05-17
品牌：热带鱼童装
平台：抖音
目标：GMV、核销金额、达人执行数
可选输入：排期表、历史周报模板
输出：Dashboard、内部复盘、下周行动清单
```

## CSV 基础汇总脚本

如果已经把原始表导出为 CSV，可以先运行：

```bash
python3 scripts/analyze_social_report.py data.csv --start 2026-05-11 --end 2026-05-17
```

脚本会输出基础指标汇总。更深入的业务诊断仍由 Codex 根据 Skill 中的诊断框架完成。

## 质量标准

报告不能只罗列 Top 排名。每条关键洞察都应包含：

```text
发现：
证据：
解释：
影响：
建议动作：
优先级：
```

## 注意事项

- 没有目标时，不编造目标完成率。
- 没有达人排期表时，不推断实探、头达、品宣、云剪等模块归属。
- 没有核销字段时，不判断真实到店质量。
- GMV 和核销金额必须分开看，GMV 不等于真实履约结果。
