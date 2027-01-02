# Rival register before testing

Reviewed 29 December 2026. Dates below are preprint months, announcements or an explicitly dated local snapshot. The testing bar is against the cheapest eligible measured rival under the same fidelity constraint. Also report the shortest regardless of errors. No third-party implementation or model was installed, trained or fetched. The already pinned public skill is the only external prompt file used. A local adaptation is labeled as such.

| Date | Source | What to compare or hold out |
|---|---|---|
| 2026-12-28 local snapshot | [Caveman ultra](https://github.com/JuliusBrussee/caveman/blob/c5c726eb6c838c476b2f92bbc87e9e732a27992b/skills/caveman/SKILL.md) | Same pinned full skill as before, plus normal and “Be brief” on identical input. |
| 2026-12-23 | [ELPAC](https://arxiv.org/abs/2612.39676) | Reflective text protocol with receiver feedback. Test a transparent prompt adaptation. The published checkpoints and tasks are not reproduced. |
| 2026-06-03 | [PACT](https://arxiv.org/abs/2606.05304) | Action-state projection. Test a local prompt for decisions, evidence, blockers and next actions. |
| 2026-09-29 | [Receiver-relative bounded coordination](https://arxiv.org/abs/2610.03769) | Account for the cost of interpretation as well as writing. Include common and unique context in the whole bill. |
| 2025-06-23 | [Agent2Agent](https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents) | A transport comparison. Count a minimal role and text-part envelope separately. Protocol features extend beyond compression. |
| 2026-12-29 specification read | [TOON](https://github.com/toon-format/spec/blob/main/SPEC.md) | Compare plain JSON and a lossless length-prefixed array of strings in TOON. Headers count. |
| 2023-10, 2024-03 | [LLMLingua](https://arxiv.org/abs/2310.05736) and [LLMLingua-2](https://arxiv.org/abs/2403.12968) | Learned prompt filters need external weights. A local extractive ablation can test deletion and damage, not their benchmark scores. |
| 2025-10 | [DeepSeek-OCR](https://arxiv.org/abs/2510.18234) | Compare a locally rendered text page and its metered visual read. The paper’s optical model is outside this setup. |
| 2023-06 | [LLMZip](https://arxiv.org/abs/2306.04050) | Lossless probability coding. Measure the price of returning plain text to a real reader even when the stored bytes compress well. |
| 2017-05, 2025-11 | [Emergent communication](https://arxiv.org/abs/1705.11192) and [LatentMAS](https://arxiv.org/abs/2511.20639) | Search discrete languages without training. Direct hidden-state exchange is unavailable in the text-only black box. Neither a simulation nor a learned latent vector is a measured rival. |

This is a scoped survey, not evidence of best-in-world performance. A published result on other agents, task distributions or proprietary states is not a measured control here.
