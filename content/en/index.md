---
id: home
title: NML · Numerical Modeling Language
description: Describe material properties, equations and workflows in NML.
status: draft
nml_version: "0.5"
bilingual: true
canonical: /en/
updated: 2026-12-14
---

# Numerical Modeling Language

Describe a physical problem in terms of materials, equations and solver steps. NML separates the model from the code generated for a specific backend.

[Read the v0.5 draft specification](https://spec.nml-lang.org/v0.5/)

## Heat conduction

The following syntax excerpt declares thermal conductivity `k`, specific heat `cp`, density `rho` and initial temperature `t0`. A complete model also needs equations and boundary conditions.

```nml
formula heat: domain
  material(
    k  = 1.0,
    cp = 1000,
    rho = 7800
  )
  parameter(t0 = 300.0)
```

## Getting started

For a full introduction, read the [NML Theory and Practice tutorial](https://book.nml-lang.org/). To check a rule, see the example in [§3.2 of the language draft](https://spec.nml-lang.org/v0.5/language-spec/lexical/#spec-3-2-注释) and read declarations against the [grammar](https://spec.nml-lang.org/v0.5/ebnf/). Benchmarks are in preparation.

## Tools and downloads

NForge Studio is the modeling environment, and NForge Core checks and builds projects. Register and download NForge Studio from [NForge Cloud](https://nforge.cn/). GiD pre- and post-processing is integrated into NForge Studio, with licences available through NewtonRank; see [GiD integration](https://www.newtonrank.com/gid.html).

## Community

Email [nml@newtonrank.com](mailto:nml@newtonrank.com) with a specification section, a minimal example and the behavior you expected.
