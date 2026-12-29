---
id: home
title: NML · 数值建模语言
description: 用 NML 描述材料属性、方程和求解流程。
status: draft
nml_version: "0.5"
bilingual: true
canonical: /
updated: 2026-12-14
---

# NML 数值建模语言

用材料、方程和求解步骤描述物理问题。NML 将模型与特定后端生成的代码分开，让读者可以直接核对数学含义。

[阅读 v0.5 规范草案](https://spec.nml-lang.org/v0.5/)

## 从热传导问题开始

下面的语法片段声明了导热系数 `k`、比热容 `cp`、密度 `rho` 和初始温度 `t0`。完整模型还需要方程与边界条件。

```nml
formula heat: domain
  material(
    k  = 1.0,
    cp = 1000,
    rho = 7800
  )
  parameter(t0 = 300.0)
```

## 快速入门

系统学习请看[《NML 理论与实践》教程](https://book.nml-lang.org/)；查条款则看[语言规范 §3.2](https://spec.nml-lang.org/v0.5/language-spec/lexical/#spec-3-2-注释) 的示例，并对照 [EBNF 语法](https://spec.nml-lang.org/v0.5/ebnf/) 阅读声明。基准测试集正在筹备中。

## 工具与下载

NForge Studio 提供建模环境，NForge Core 用于校验和构建项目。请到 [NForge Cloud](https://nforge.cn/) 注册并下载 NForge Studio。GiD 前后处理已作为组件集成于 NForge Studio，并通过 NewtonRank 提供授权许可，详见 [GiD 集成](https://www.newtonrank.com/gid.html)。

## 社区

欢迎将规范章节号、最小示例和预期行为发到 [nml@newtonrank.com](mailto:nml@newtonrank.com)。
