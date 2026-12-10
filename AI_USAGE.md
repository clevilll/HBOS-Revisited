# AI Usage and Disclosure

## 1. Purpose and Scope

Generative AI was used as a supplementary programming and prototyping tool to support the reproducibility and computational optimization of existing outlier detection algorithms.

The objective was to introduce minimal and targeted implementation improvements while preserving the original algorithmic principles.

## 2. AI Tool and Model Information

| Attribute | Details |
|---|---|
| Provider | OpenAI |
| Tool | ChatGPT |
| LLM version | GPT-6.2 (current documentation session) |
| Access method | ChatGPT web interface |
| Access date | 2026-12-10 (current documentation session) |
| Historical model versions | To be documented where available |
| Purpose | AI-assisted programming, debugging, optimization, testing, and documentation |

## 3. AI-Assisted Development Activities

| Activity | Purpose |
|---|---|
| Source-code analysis | Compare available Java and Python implementations |
| Bug identification | Identify implementation flaws and numerical inconsistencies |
| Bottleneck identification | Investigate computational inefficiencies |
| Minimal code modification | Address identified issues while preserving algorithmic principles |
| Code optimization | Improve computational efficiency through vectorization |
| Unit testing | Validate implementation correctness |
| Experimental notebooks | Support reproducible comparative evaluation |

## 4. Representative Prompts

The following prompts are reconstructed examples illustrating the development workflow rather than verbatim historical records.

| ID | Representative prompt |
|:---:|---|
| P01 | Compare the original RapidMiner Java implementation of HBOS with available Python implementations and identify inconsistencies. |
| P02 | Identify potential bugs and flaws in static and dynamic histogram binning. |
| P03 | Identify computational bottlenecks and propose minimal code modifications. |
| P04 | Optimize the implementation using NumPy while preserving the original anomaly scoring mechanism. |
| P05 | Develop unit tests for histogram boundaries, duplicate values, constant features, and unseen observations. |
| P06 | Compare the original and optimized implementations in terms of detection performance, numerical consistency, and execution time. |

## 5. AI-Assisted Development Log

| Date | LLM version | Prompt ID | Affected file | Related commit | Validation |
|---|---|:---:|---|---|---|
| To be documented | To be confirmed | P01–P06 | hbos_rapidminer.py | Pending | Source-code review and unit tests |
| 2026-12-10 | GPT-6.2 | — | AI_USAGE.md | Pending | Human review of disclosure |

## 6. Human Oversight and Validation

The development workflow includes:

- Reviewing original scientific publications.
- Examining available reference implementations.
- Communicating with original algorithm developers regarding identified issues.
- Reviewing AI-generated suggestions and code modifications.
- Performing unit tests and comparative experiments.
- Evaluating numerical consistency and computational efficiency.

## 7. Limitations

AI-generated code and recommendations may contain errors, methodological inconsistencies, or unintended algorithmic modifications.

Consequently, AI-assisted contributions require independent human review and experimental validation.

## 8. Attribution and Scientific Responsibility

Generative AI is not considered the originator of the underlying outlier detection algorithms.

Original algorithmic contributions remain attributed to their respective authors. The project maintainer retains responsibility for implementation correctness, methodological decisions, experimental results, and scientific claims.

## 9. Disclosure Status

This document is maintained throughout the research and development process. Historical prompts, model versions, access dates, and associated code modifications will be recorded where available.
