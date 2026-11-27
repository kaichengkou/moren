# Gemini 文字冒险 GM 技能

一个专门为 Gemini 写的角色扮演文字冒险（文游 / 跑团 / 互动小说）主持人技能。它让 Gemini 担任 GM，负责叙述、扮演 NPC、裁定规则、真实掷骰，并管理状态栏和存档。

## 针对 Gemini 的设计

这些规则专门压制 Gemini 在角色扮演中常见的毛病：

| 常见问题 | 对应规则 |
|---|---|
| 替玩家说话、做决定、写心理活动 | 铁律一"玩家主权"，加上发送前自检 |
| 每回合先复述玩家输入 | 正文硬性要求：直接从结果写起 |
| 正文里用标题、列表、大量粗体 | 正文必须是散文，粗体最多一处 |
| 每回合以"你会怎么做？"或编号选项结尾 | 禁止这样收尾，改成场景悬念；需要提示时开"建议模式" |
| 套话（"嘴角勾起一抹弧度""空气仿佛凝固了"） | 中英文禁用表、替换写法、5 回合内不重复 |
| NPC 一味讨好主角，困难轻易解决 | NPC 动机卡、信息隔离、关系值、失败也推进 |
| 一回合写好几个场景 | 一回合只推进到下一个决策点 |
| 为了剧情"挑"骰子 | 能执行代码就必须用代码掷骰，并附 `roll.py` 脚本 |
| 长对话中前后矛盾 | 每回合内部账本、自包含存档、"先确立的事实优先" |
| 输出思考过程、总结升华、道德说教 | 写进自检清单 |

按 Gemini 3 的提示写法，规则写得直接、有结构，最关键的自检清单放在末尾。

## 目录结构

```
rpg-text-adventure/            # 技能本体（Agent Skills 格式）
├── SKILL.md                   # 核心规则：铁律、回合流程、输出格式、自检
├── references/
│   ├── session-zero.md        # 开局问卷、快速开局、建角色、导入设定、开场写法
│   ├── narration-style.md     # 文风档位、写作基本功、节奏、对话、禁用套话表、好坏对照
│   ├── game-mechanics.md      # 检定、掷骰、结果分级、战斗、伤害与死亡、资源、时钟、成长、d100
│   ├── world-and-npc.md       # 世界设定、NPC 卡、关系值、势力、伏笔、三线索原则、感情线、同伴
│   ├── state-tracking.md      # 状态栏三档、内部账本、存档、读档、长对话记忆
│   ├── commands.md            # 玩家指令与 /设置 选项
│   └── genre-presets.md       # 11 个题材预设
├── assets/
│   ├── save-template.md       # 存档格式（自包含，可在新对话中读档）
│   └── character-sheet.md     # 角色卡格式
└── scripts/
    └── roll.py                # 掷骰脚本（只用标准库）

hogwarts-rpg/                  # 霍格沃茨专版（独立技能，可单独安装）
├── SKILL.md                   # 七条铁律、回合流程、霍格沃茨机制速览、专属自检
├── references/
│   ├── session-zero.md        # 年代问卷、建角色、魔杖仪式、分院仪式、开场位置
│   ├── eras-and-canon.md      # 五个年代、各年代在任教职工、原作事件、原作人物扮演要点
│   ├── magic.md               # 施咒规则、掌握度、分年级咒语表与 DC、走火、决斗、魔药、硬规则
│   ├── school-life.md         # 校历、作息、课表、作业成绩、O.W.L.s、学院杯、巡查时钟、魁地奇
│   ├── wizarding-world.md     # 四大学院、城堡、禁林、霍格莫德、对角巷、魔法社会、货币、生物
│   ├── story.md               # 学年主线结构、18 个原创钩子、原创 NPC、多学年长线
│   ├── style.md               # 文风、人民文学版 / 皇冠版译名对照、楼层说法、题材套话
│   └── core/                  # 通用规则（从 rpg-text-adventure 复制，冲突时以霍格沃茨文件为准）
├── assets/                    # 学生卡、存档模板
└── scripts/roll.py

gem/
├── GEM_INSTRUCTIONS.md        # 通用版单文件，用于 Gemini Gem / AI Studio 系统指令
└── HOGWARTS_GEM.md            # 霍格沃茨版单文件
```

## 安装与使用

### 方式一：Gemini CLI（完整版）

Gemini CLI 支持 Agent Skills。

```bash
# 安装到用户目录（所有项目可用）
gemini skills install ./rpg-text-adventure

# 或者手动复制
cp -r rpg-text-adventure ~/.gemini/skills/

# 只在当前项目使用
cp -r rpg-text-adventure .gemini/skills/
```

在会话里输入 `/skills list` 确认已加载，然后直接说"来玩文字冒险"或"开团"。技能会自动激活，掷骰时会调用 `scripts/roll.py`。

### 方式二：Gemini 应用里的 Gem

1. 新建 Gem，把 `gem/GEM_INSTRUCTIONS.md` 的全部内容粘贴进"说明"（Instructions）。
2. （推荐）把 `rpg-text-adventure/references/` 下的文件和 `assets/save-template.md` 上传为 Gem 的知识文件，Gem 遇到细节时会去查。
3. 保存后对 Gem 说"开始"。

### 方式三：Google AI Studio / API

- 把 `gem/GEM_INSTRUCTIONS.md` 放进 System Instructions。
- 打开 **Code execution**，掷骰就是真随机。
- Gemini 3 系列建议保持默认 temperature（1.0）。如果更在意前后一致，可以把 thinking level 调高。

### 霍格沃茨专版

安装方式同上，把 `rpg-text-adventure` 换成 `hogwarts-rpg`，Gem 用 `gem/HOGWARTS_GEM.md`，知识文件上传 `hogwarts-rpg/references/` 下的文件。

相比通用版，它额外处理了这些问题：

- **原作一致性**：五个可选年代，各年代在任教职工表，救世主时代每学年的背景事件和黑魔法防御术教授，按年代判断地点是否存在；拿不准的原作细节用原创填补，不编造。
- **原作人物不抢戏**：PC 不能代替原作主角；教授按原作性格行事，不当救星。
- **魔法有门槛**：咒语按年级学习，掌握度分四档，施咒 DC 取决于熟练度；有走火表；魔法世界的硬规则不能为剧情打破。
- **校园时间轴**：日期和时段、课表、作业截止、宵禁、学院杯、期末与 O.W.L.s。
- **专属玩法**：魔杖仪式（杖芯带机制）、分院帽对话（学院由玩家定）、巡查时钟（夜游被谁抓）、魁地奇关键时刻结算、决斗礼仪、多步熬魔药。
- **译名**：人民文学版与台湾皇冠版可切换，楼层用中文说法。
- **未成年人**：感情线有明确的年龄边界。

建议玩法：开局回"默认"，从 1980 年代中期一年级开始。这段时间原作写得少，原创空间最大，又能见到熟悉的教授。

## 游玩速查

```
开始                 → 开局问卷（全部回"默认"也可以）
直接开始             → 随机题材和角色，马上开场
（OOC：……）或 //……   → 场外对话
/状态 /背包 /角色     → 查看状态
/存档                → 生成存档，复制保存
读档：<粘贴存档>      → 在新对话中继续
/重写 短一点          → 重写上一回合
/设置 篇幅 短         → 调整设置
/建议 开              → 每回合给 2–3 个行动提示
/帮助                → 全部指令
```

对话很长（一百回合以上）后，建议 `/存档`，再拿存档开一个新对话继续，体验更稳定。

## 掷骰脚本

```bash
python3 rpg-text-adventure/scripts/roll.py 1d20+3 --dc 15      # 1d20+3 [12]+3 = 15 vs DC 15 → 成功
python3 rpg-text-adventure/scripts/roll.py 1d20+2 adv --dc 12  # 优势
python3 rpg-text-adventure/scripts/roll.py 2d6+1 1d4           # 一次掷多组
python3 rpg-text-adventure/scripts/roll.py 4d6kh3              # 4d6 取最高 3 个
python3 rpg-text-adventure/scripts/roll.py d100 --skill 45     # d100 技能检定
```

## 自定义

- 改默认值：`SKILL.md` 第三节（篇幅、状态栏）和 `references/session-zero.md` 的问卷默认值。
- 加题材：在 `references/genre-presets.md` 按同样的格式追加。
- 加套话：在 `references/narration-style.md` 第 5 节追加你在实际游玩中发现的口癖。
- 改规则：`references/game-mechanics.md`；改完同步更新 `gem/GEM_INSTRUCTIONS.md` 的"规则"一节。
