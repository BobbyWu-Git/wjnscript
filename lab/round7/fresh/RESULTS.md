# Frozen confirmation

[Method](../METHOD.md) · [Per-job CSV](jobs.csv) · [Turn counts](result.json) · [Machine-readable records](../../../results/README.md)

## Whole jobs

| Approach | Right | CLI total | Versus normal | Credits | Read | Written | Exchange | Calls | Asked back |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 20/20 | 1,314,526 | 100.00% | 7.833 | 35,356 | 448 | 35,804 | 56 | 0 |
| Be brief | 20/20 | 1,314,553 | 100.00% | 7.823 | 35,493 | 388 | 35,881 | 56 | 0 |
| Caveman full | 18/20 | 1,414,399 | 107.60% | 13.450 | 135,393 | 400 | 135,793 | 56 | 0 |
| Caveman ultra | 16/20 | 1,414,389 | 107.60% | 13.062 | 135,376 | 349 | 135,725 | 56 | 0 |
| WJNscript TALK | 19/20 | 1,342,696 | 102.14% | 8.886 | 40,360 | 789 | 41,149 | 57 | 18 |
| TALK + READ | 20/20 | 1,292,982 | 98.36% | 6.794 | 13,841 | 623 | 14,464 | 56 | 8 |

Exchange counts visible inputs and outputs on o200k_base. CLI totals count all reported inputs and outputs. Read includes the instruction in each fresh context, project files, board entries and previous turns supplied again. Costs use the [standard Codex rates](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business).

| Approach | Uncached | Cached | Generated | Reported reasoning | Approx. startup tokens | Startup credit share¹ | Artifact writing² | Source reads | Paste |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 92,222 | 1,221,632 | 672 | 0 | 1,278,498 | 75.29%–96.73% | 61 | 30,515 | 0 |
| Be brief | 92,309 | 1,221,632 | 612 | 0 | 1,278,448 | 75.36%–96.91% | 61 | 30,515 | 168 |
| Caveman full | 205,455 | 1,208,320 | 624 | 0 | 1,278,382 | 48.51%–96.32% | 61 | 30,515 | 100,072 |
| Caveman ultra | 197,560 | 1,216,256 | 573 | 0 | 1,278,440 | 47.08%–96.31% | 61 | 30,515 | 100,072 |
| WJNscript TALK | 110,766 | 1,230,848 | 1,082 | 61 | 1,301,254 | 74.25%–95.82% | 81 | 30,515 | 3,819 |
| TALK + READ | 70,489 | 1,221,632 | 861 | 12 | 1,278,280 | 86.65%–96.32% | 61 | 5,067 | 3,752 |

¹ The CLI did not identify which input tokens were cached. The range assigns as many cached tokens as possible to overhead or to the visible prompt, per turn. Estimated overhead includes client instructions, framing and counter differences.

² Artifact writing includes proposed and final configuration lines. It overlaps communication when a draft is reviewed. Reasoning tokens are a subset of generated tokens. A zero does not establish absence of reasoning.

## Agent communication

| Approach | Orders, messages and retrieval | Share of ultra | Without style paste | Replies written³ | Received on board | Nonempty sends | Quiet | Words per send | Opens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 4,259 | 5.14% | 4,259 | 238 | 401 | 23 | 9 | 6.65 | 36 |
| Be brief | 4,331 | 5.23% | 4,199 | 209 | 370 | 25 | 7 | 5.04 | 36 |
| Caveman full | 82,820 | 100.04% | 4,192 | 206 | 366 | 25 | 7 | 4.64 | 36 |
| Caveman ultra | 82,783 | 100.00% | 4,155 | 186 | 349 | 23 | 9 | 4.30 | 36 |
| WJNscript TALK | 8,720 | 10.53% | 5,705 | 530 | 1,522 | 26 | 7 | 15.15 | 37 |
| TALK + READ | 7,513 | 9.08% | 4,565 | 395 | 550 | 23 | 9 | 12.57 | 36 |

³ Includes preliminary text and the transport representation of an empty reply. The coordination total includes all role orders, message writing, every prior response supplied again, shared board reads, lookup replies and style instructions in the three team job types. Project source reads are charged in the whole job. See the sensitivity check below.

- WJNscript TALK met the tenth target on 10 of 12 team jobs. Removing style prompts from both sides leaves 137.30% of ultra. Including all project-file reads in communication gives 29.53% of ultra. Coordination was 0.65% of all reported job tokens.
- TALK + READ met the tenth target on 11 of 12 team jobs. Removing style prompts from both sides leaves 109.87% of ultra. Including all project-file reads in communication gives 10.77% of ultra. Coordination was 0.58% of all reported job tokens.

## By workflow

| Workflow | Approach | Done | CLI total | Exchange | Written | Asks |
|---|---|---:|---:|---:|---:|---:|
| lead | Normal | 4/4 | 280,761 | 6,727 | 94 | 0 |
| lead | Be brief | 4/4 | 280,777 | 6,751 | 88 | 0 |
| lead | Caveman full | 4/4 | 302,050 | 28,166 | 92 | 0 |
| lead | Caveman ultra | 4/4 | 302,104 | 28,136 | 76 | 0 |
| lead | WJNscript TALK | 4/4 | 281,579 | 7,555 | 107 | 1 |
| lead | TALK + READ | 4/4 | 276,882 | 2,858 | 103 | 2 |
| chain | Normal | 4/4 | 469,876 | 13,252 | 35 | 0 |
| chain | Be brief | 4/4 | 470,026 | 13,320 | 40 | 0 |
| chain | Caveman full | 4/4 | 505,676 | 48,994 | 37 | 0 |
| chain | Caveman ultra | 4/4 | 505,713 | 48,993 | 36 | 0 |
| chain | WJNscript TALK | 3/4 | 495,621 | 16,039 | 303 | 13 |
| chain | TALK + READ | 4/4 | 462,463 | 5,747 | 159 | 5 |
| review | Normal | 4/4 | 280,674 | 6,636 | 146 | 0 |
| review | Be brief | 4/4 | 280,622 | 6,616 | 118 | 0 |
| review | Caveman full | 4/4 | 302,036 | 28,016 | 114 | 0 |
| review | Caveman ultra | 4/4 | 301,974 | 28,010 | 111 | 0 |
| review | WJNscript TALK | 4/4 | 281,413 | 7,502 | 177 | 3 |
| review | TALK + READ | 4/4 | 276,678 | 2,752 | 170 | 1 |
| solo | Normal | 4/4 | 188,708 | 6,026 | 24 | 0 |
| solo | Be brief | 4/4 | 188,638 | 6,050 | 24 | 0 |
| solo | Caveman full | 4/4 | 203,002 | 20,322 | 24 | 0 |
| solo | Caveman ultra | 4/4 | 202,998 | 20,322 | 24 | 0 |
| solo | WJNscript TALK | 4/4 | 189,313 | 6,627 | 58 | 1 |
| solo | TALK + READ | 4/4 | 184,687 | 1,989 | 59 | 0 |
| human | Normal | 4/4 | 94,507 | 3,163 | 149 | 0 |
| human | Be brief | 4/4 | 94,490 | 3,144 | 118 | 0 |
| human | Caveman full | 2/4 | 101,635 | 10,295 | 133 | 0 |
| human | Caveman ultra | 0/4 | 101,600 | 10,264 | 102 | 0 |
| human | WJNscript TALK | 4/4 | 94,770 | 3,426 | 144 | 0 |
| human | TALK + READ | 4/4 | 92,272 | 1,118 | 132 | 0 |

## Each project

Each cell is total CLI tokens. An × means the job failed. The JSON file has every input, output and cost count by job, including tokens for each repeated read.

| Job | Normal | Be brief | Caveman full | Caveman ultra | WJNscript TALK | TALK + READ |
|---|---:|---:|---:|---:|---:|---:|
| 00 lead | 70,196 | 70,197 | 75,546 | 75,537 | 70,390 | 69,240 |
| 01 chain | 117,486 | 117,505 | 126,424 | 126,431 | 141,822 × | 115,582 |
| 02 review | 70,163 | 70,156 | 75,508 | 75,498 | 70,327 | 69,176 |
| 03 solo | 47,181 | 47,187 | 50,751 | 50,751 | 47,336 | 46,178 |
| 04 human | 23,626 | 23,619 | 25,403 | 25,399 × | 23,691 | 23,117 |
| 05 lead | 70,178 | 70,193 | 75,424 | 75,541 | 70,408 | 69,220 |
| 06 chain | 117,498 | 117,506 | 126,417 | 126,423 | 117,899 | 115,591 |
| 07 review | 70,165 | 70,162 | 75,514 | 75,512 | 70,396 | 69,188 |
| 08 solo | 47,175 | 47,093 | 50,751 | 50,751 | 47,334 | 46,159 |
| 09 human | 23,621 | 23,625 | 25,411 × | 25,398 × | 23,694 | 23,116 |
| 10 lead | 70,195 | 70,200 | 75,539 | 75,541 | 70,391 | 69,220 |
| 11 chain | 117,492 | 117,506 | 126,412 | 126,433 | 117,863 | 115,594 |
| 12 review | 70,167 | 70,144 | 75,510 | 75,508 | 70,330 | 69,108 |
| 13 solo | 47,177 | 47,183 | 50,755 | 50,749 | 47,334 | 46,174 |
| 14 human | 23,629 | 23,620 | 25,412 | 25,400 × | 23,692 | 23,025 |
| 15 lead | 70,192 | 70,187 | 75,541 | 75,485 | 70,390 | 69,202 |
| 16 chain | 117,400 | 117,509 | 126,423 | 126,426 | 118,037 | 115,696 |
| 17 review | 70,179 | 70,160 | 75,504 | 75,456 | 70,360 | 69,206 |
| 18 solo | 47,175 | 47,175 | 50,745 | 50,747 | 47,309 | 46,176 |
| 19 human | 23,631 | 23,626 | 25,409 × | 25,403 × | 23,693 | 23,014 |

## Fixed gates

| Approach | Accuracy | Person | Tenth overall | Tenth every job | Cheapest exchange | Fewest CLI tokens |
|---|---|---|---|---|---|---|
| WJNscript TALK | yes | yes | no | no | no | no |
| TALK + READ | yes | yes | yes | no | yes | yes |
