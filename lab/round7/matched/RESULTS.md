# Development with the clarified inventory tool

[Method](../METHOD.md) · [Per-job CSV](jobs.csv) · [Turn counts](result.json) · [Machine-readable records](../../../results/README.md)

## Whole jobs

| Approach | Right | CLI total | Versus normal | Credits | Read | Written | Exchange | Calls | Asked back |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 9/15 | 1,033,186 | 100.00% | 7.219 | 28,274 | 396 | 28,670 | 44 | 5 |
| Be brief | 10/15 | 985,914 | 95.42% | 5.710 | 26,516 | 252 | 26,768 | 42 | 2 |
| Caveman full | 10/15 | 1,060,868 | 102.68% | 9.457 | 101,461 | 254 | 101,715 | 42 | 1 |
| Caveman ultra | 10/15 | 1,060,675 | 102.66% | 11.600 | 101,458 | 248 | 101,706 | 42 | 0 |
| WJNscript TALK | 13/15 | 989,170 | 95.74% | 7.773 | 29,916 | 193 | 30,109 | 42 | 0 |
| TALK + READ | 10/15 | 970,165 | 93.90% | 4.930 | 10,825 | 174 | 10,999 | 42 | 0 |

Exchange counts visible inputs and outputs on o200k_base. CLI totals count all reported inputs and outputs. Read includes the instruction in each fresh context, project files, board entries and previous turns supplied again. Costs use the [standard Codex rates](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business).

| Approach | Uncached | Cached | Generated | Reported reasoning | Approx. startup tokens | Startup credit share¹ | Artifact writing² | Source reads | Paste |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 94,630 | 937,984 | 572 | 0 | 1,004,340 | 78.44%–97.04% | 55 | 22,886 | 0 |
| Be brief | 65,896 | 919,552 | 466 | 44 | 958,932 | 74.74%–96.80% | 68 | 22,886 | 126 |
| Caveman full | 140,855 | 919,552 | 461 | 35 | 958,946 | 45.14%–96.10% | 56 | 22,886 | 75,054 |
| Caveman ultra | 185,972 | 874,240 | 463 | 45 | 958,754 | 55.27%–96.82% | 59 | 22,886 | 75,054 |
| WJNscript TALK | 109,072 | 879,616 | 482 | 117 | 958,772 | 79.21%–97.49% | 47 | 22,886 | 3,570 |
| TALK + READ | 50,110 | 919,552 | 503 | 157 | 958,837 | 86.47%–96.90% | 47 | 3,800 | 3,570 |

¹ The CLI did not identify which input tokens were cached. The range assigns as many cached tokens as possible to overhead or to the visible prompt, per turn. Estimated overhead includes client instructions, framing and counter differences.

² Artifact writing includes proposed and final configuration lines. It overlaps communication when a draft is reviewed. Reasoning tokens are a subset of generated tokens. A zero does not establish absence of reasoning.

## Agent communication

| Approach | Orders, messages and retrieval | Share of ultra | Without style paste | Replies written³ | Received on board | Nonempty sends | Quiet | Words per send | Opens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 5,077 | 8.18% | 5,077 | 271 | 2,056 | 21 | 5 | 8.62 | 29 |
| Be brief | 3,143 | 5.07% | 3,044 | 122 | 238 | 18 | 6 | 4.17 | 27 |
| Caveman full | 62,049 | 100.01% | 3,078 | 139 | 255 | 18 | 6 | 4.61 | 27 |
| Caveman ultra | 62,044 | 100.00% | 3,073 | 137 | 252 | 19 | 5 | 4.16 | 27 |
| WJNscript TALK | 5,750 | 9.27% | 2,945 | 67 | 194 | 18 | 6 | 2.28 | 27 |
| TALK + READ | 5,741 | 9.25% | 2,936 | 63 | 189 | 18 | 6 | 1.83 | 27 |

³ Includes preliminary text and the transport representation of an empty reply. The coordination total includes all role orders, message writing, every prior response supplied again, shared board reads, lookup replies and style instructions in the three team job types. Project source reads are charged in the whole job. See the sensitivity check below.

- WJNscript TALK met the tenth target on 9 of 9 team jobs. Removing style prompts from both sides leaves 95.83% of ultra. Including all project-file reads in communication gives 28.55% of ultra. Coordination was 0.58% of all reported job tokens.
- TALK + READ met the tenth target on 9 of 9 team jobs. Removing style prompts from both sides leaves 95.54% of ultra. Including all project-file reads in communication gives 10.91% of ultra. Coordination was 0.59% of all reported job tokens.

## By workflow

| Workflow | Approach | Done | CLI total | Exchange | Written | Asks |
|---|---|---:|---:|---:|---:|---:|
| lead | Normal | 1/3 | 210,587 | 5,072 | 107 | 1 |
| lead | Be brief | 1/3 | 210,627 | 5,080 | 103 | 2 |
| lead | Caveman full | 1/3 | 226,716 | 21,136 | 97 | 1 |
| lead | Caveman ultra | 1/3 | 226,693 | 21,123 | 92 | 0 |
| lead | WJNscript TALK | 2/3 | 211,318 | 5,690 | 24 | 0 |
| lead | TALK + READ | 1/3 | 207,851 | 2,167 | 21 | 0 |
| chain | Normal | 2/3 | 400,058 | 11,913 | 147 | 4 |
| chain | Be brief | 3/3 | 352,515 | 9,984 | 28 | 0 |
| chain | Caveman full | 3/3 | 379,285 | 36,750 | 31 | 0 |
| chain | Caveman ultra | 3/3 | 379,247 | 36,744 | 28 | 0 |
| chain | WJNscript TALK | 3/3 | 353,663 | 11,214 | 28 | 0 |
| chain | TALK + READ | 3/3 | 346,878 | 4,398 | 28 | 0 |
| review | Normal | 3/3 | 210,392 | 4,871 | 54 | 0 |
| review | Be brief | 3/3 | 210,404 | 4,871 | 41 | 0 |
| review | Caveman full | 3/3 | 226,458 | 20,943 | 49 | 0 |
| review | Caveman ultra | 3/3 | 226,381 | 20,960 | 58 | 0 |
| review | WJNscript TALK | 3/3 | 211,134 | 5,617 | 44 | 0 |
| review | TALK + READ | 3/3 | 207,584 | 2,063 | 43 | 0 |
| solo | Normal | 3/3 | 141,441 | 4,517 | 18 | 0 |
| solo | Be brief | 3/3 | 141,559 | 4,535 | 18 | 0 |
| solo | Caveman full | 3/3 | 152,253 | 15,239 | 18 | 0 |
| solo | Caveman ultra | 3/3 | 152,209 | 15,239 | 18 | 0 |
| solo | WJNscript TALK | 3/3 | 141,991 | 5,027 | 18 | 0 |
| solo | TALK + READ | 3/3 | 138,557 | 1,547 | 18 | 0 |
| human | Normal | 0/3 | 70,708 | 2,297 | 70 | 0 |
| human | Be brief | 0/3 | 70,809 | 2,298 | 62 | 0 |
| human | Caveman full | 0/3 | 76,156 | 7,647 | 59 | 0 |
| human | Caveman ultra | 0/3 | 76,145 | 7,640 | 52 | 0 |
| human | WJNscript TALK | 2/3 | 71,064 | 2,561 | 79 | 0 |
| human | TALK + READ | 0/3 | 69,295 | 824 | 64 | 0 |

## Each project

Each cell is total CLI tokens. An × means the job failed. The JSON file has every input, output and cost count by job, including tokens for each repeated read.

| Job | Normal | Be brief | Caveman full | Caveman ultra | WJNscript TALK | TALK + READ |
|---|---:|---:|---:|---:|---:|---:|
| 00 lead | 70,176 × | 70,184 × | 75,566 × | 75,538 × | 70,435 | 69,322 × |
| 01 chain | 117,490 | 117,511 | 126,431 | 126,431 | 117,825 | 115,645 |
| 02 review | 70,110 | 70,117 | 75,465 | 75,373 | 70,364 | 69,182 |
| 03 solo | 47,085 | 47,187 | 50,749 | 50,749 | 47,351 | 46,187 |
| 04 human | 23,508 × | 23,603 × | 25,385 × | 25,380 × | 23,686 | 23,115 × |
| 05 lead | 70,174 × | 70,237 × | 75,554 × | 75,585 × | 70,483 × | 69,228 |
| 06 chain | 165,084 × | 117,503 | 126,429 | 126,395 | 117,917 | 115,641 |
| 07 review | 70,175 | 70,166 | 75,528 | 75,508 | 70,406 | 69,222 |
| 08 solo | 47,179 | 47,187 | 50,751 | 50,749 | 47,345 | 46,181 |
| 09 human | 23,598 × | 23,602 × | 25,385 × | 25,383 × | 23,693 | 23,070 × |
| 10 lead | 70,237 | 70,206 | 75,596 | 75,570 | 70,400 | 69,301 × |
| 11 chain | 117,484 | 117,501 | 126,425 | 126,421 | 117,921 | 115,592 |
| 12 review | 70,107 | 70,121 | 75,465 | 75,500 | 70,364 | 69,180 |
| 13 solo | 47,177 | 47,185 | 50,753 | 50,711 | 47,295 | 46,189 |
| 14 human | 23,602 × | 23,604 × | 25,386 × | 25,382 × | 23,685 × | 23,110 × |

## Fixed gates

| Approach | Accuracy | Person | Tenth overall | Tenth every job | Cheapest exchange | Fewest CLI tokens |
|---|---|---|---|---|---|---|
| WJNscript TALK | yes | yes | yes | yes | no | no |
| TALK + READ | yes | yes | yes | yes | yes | yes |

Only the solo workflow was rerun with a clarification that the host executes the request. [Original receipts](../dev/runs) · [Replacement solo receipts](../tools/runs). All other rows are shared with development. These are paired diagnostic views of the same projects.
