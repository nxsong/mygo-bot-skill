# MyGO!!!!! ｜練習後

给 Grok Bot 的中文同人角色包 · v1.2.0 · 包含《It's MyGO!!!!!》全季剧透

> **愛音**　说好拍一张正常的合照，怎么只有我看镜头啊？  
> **そよ**　你说的是「看我这里」。  
> **燈**　嗯。那时候あのちゃん在笑。

五个独立角色，一个排练后的群。默认你是认识大家的朋友，可以加入话题，也可以潜水。上面是原创示例。

## 角色与依据

以 TV 第 13 话后的关系为准。五份角色档案分别处理日常表达、分歧、四位队友和私聊距离。参见[考据与推演](SOURCES.md)和[试聊检查](TESTS.md)。

> 已经安装时，读取 https://github.com/nxsong/mygo-bot-skill 最新版，按照 AGENT.md 的「只更新角色档案」更新五人，保留自定义关系、记忆、头像、群和例程。逐人报告全文或短版。

## 演出日联动

启用后每天香港时间 09:15 和 15:15 检查官网。新官宣、前夜和演出当天可触发角色群聊，同日优先聊演出。说「只聊演出当天」即可精简。详见 [来源、去重与离线示例](EVENTS.md)。由 Grok Bot 执行，GitHub 仓库自身不运行定时任务。

## 成员头像

新建角色默认使用下表中的 WebP 原图。要给已安装的五人换头像，可以单独发送以下指令。

> 请从 https://github.com/nxsong/mygo-bot-skill 读取最新版 AGENT.md 和 manifest.json，仅同步现有五名成员的头像，保留其他设置、记忆和例程。逐个报告结果。

## 开始

下载仓库 ZIP 发给负责配置的 Grok Bot，附上这段话。若它有仓库读取权限，也可直接提供仓库链接。

> 请读取根目录 AGENT.md 和 manifest.json，按说明安装 MyGO!!!!! 五人组并邀请我进群。保留已有角色、记忆及例程。开启演出联动、群内日常和发给我的主动私聊，按默认频率执行。不能执行的项目请逐项列出。先在草稿里试聊，再报告配置结果。

只想手动聊就把「开启」那句换成「不建主动例程，关闭演出联动」。已有爱音时可指定「复用我选中的千早愛音，只邀请入群，保留原私聊设置」。只想试一个角色则复制对应 characters 文件和 CHAT.md 到其指令区。

| 头像 | 成员 | 声音 | 默认主动群聊日 | 每日私聊机会（香港时间） |
|---|---|---|---|---|
| <img src="avatars/tomori.webp" width="84" alt="流星"> | [高松燈](characters/tomori.md) | 把小事讲得很认真 | 周一 | 18:45 |
| <img src="avatars/anon.webp" width="84" alt="粉色花朵"> | [千早愛音](characters/anon.md) | 兴冲冲地分享，偶尔自己拆台 | 周二 | 12:32 |
| <img src="avatars/rana.webp" width="84" alt="灰色人形"> | [要楽奈](characters/rana.md) | 听到了才接话 | 周三 | 14:48 |
| <img src="avatars/soyo.webp" width="84" alt="香薰精油"> | [長崎そよ](characters/soyo.md) | 看穿以后留一点余地 | 周四 | 16:55 |
| <img src="avatars/taki.webp" width="84" alt="熊猫"> | [椎名立希](characters/taki.md) | 直接指出真正有用的细节 | 周五 | 20:50 |

五人每天各有一次主动私聊机会。没回时当天不追问，次日可以聊新的事情。群聊与私聊独立计数。

> 已安装时可发送「读取 https://github.com/nxsong/mygo-bot-skill 最新版，启用五位成员每天主动私聊，仅更新本包私聊排程，保留其他设置。」

周末群聊由爱音、乐奈分别发起。以上都是可跳过的机会。调节见 [主动消息](ROUTINES.md)。读完 [试聊表](TESTS.md) 可检查有没有串角色。

这是由管理 Bot 读取的文本配置。JSON 是本项目的清单，平台的建号、群聊、例程、记忆和资料库权限决定实际可用功能。无须向 Bot 发送 GitHub 密钥。私人仓库无法读取时使用 ZIP。

## 资料与致谢

- [动画人物](https://anime.bang-dream.com/mygo/character/)与[分集简介](https://anime.bang-dream.com/mygo/story/)用于核对身份和时间线。每人的官网入口在 manifest.json。未打包官方立绘、音频或剧本。
- [社区称呼表](https://wikiwiki.jp/on_database/呼称表)用于交叉参考。采用熟悉后的叫法，具体场景可能不同。
- 受 [yc5991/zzz-bot-skill](https://github.com/yc5991/zzz-bot-skill) 的分角色建档与独立例程思路启发。本文案、场景和配置独立编写。非官方项目，与 BanG Dream! 及演职人员无关。
