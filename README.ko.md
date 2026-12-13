<div align="center">

<img src="docs/minash.png" alt="Minash Plugins" width="760">

<strong>PPT와 합계, AI 답변을 한 번 더 확인하세요</strong>

Archforge는 PPT에서 글자가 겹친 곳을 찾고, Check My Totals는 주문표의 어느 행 때문에 합계가 바뀌었는지 짚어줍니다. AI가 답을 바꿨다면 Don’t Just Agree로 어느 쪽이 근거에 맞는지 확인하세요.

[설치 없이 브라우저에서 PPT 검사하기](https://love-ash.github.io/archforge/)

[![3 plugins](https://img.shields.io/badge/plugins-3-b36c08)](docs/sources.md)
[![4 skills](https://img.shields.io/badge/skills-4-2354b8)](#사용-예시)
[![Plugin licenses MIT](https://img.shields.io/badge/license-MIT-c64325)](docs/sources.md)

[사용 예시](#사용-예시) · [Codex](#codex) · [Claude Code](#claude-code) · [ChatGPT](#chatgpt) · [English](README.md)

![2번 슬라이드에서 겹친 수치, 합계 차이 200.20의 원인인 주문 한 행, 전체 좌석 점유율 65%를 확인하는 과정](docs/showcase-ko.gif)

<sub>[슬라이드](https://github.com/Love-Ash/archforge/blob/2ea22a78b5a886cfe6bd33f4b7458e8d7ccbf07e/examples/broken.pptx), [주문표](https://github.com/Love-Ash/check-my-totals/blob/8be1cdd0205c933bb4bed5faeb63671d5011d5ad/practice/raw.csv), [좌석 점유율](https://github.com/Love-Ash/dont-just-agree/blob/main/README.ko.md) 예제를 그림으로 재구성했습니다.</sub>

</div>

## 사용 예시

### <img src="docs/archforge.png" width="36" align="absmiddle" alt=""> Archforge

> 글자가 겹치는 슬라이드 번호를 알려줘. 원본은 그대로 둬.

2번 슬라이드에서 영업이익률이 보이시나요? 매출 성장률과 겹쳐서 알아보기 어렵습니다. Archforge는 두 문구가 얼마나 겹치는지 추정합니다.

```text
W15   슬라이드 2   약 69% 겹침
      매출 성장률 +18%
      영업이익률 12.4%
```

두 수치를 나란히 배치한 수정본을 검사하면 이 경고가 사라집니다.

[원본 PPT](https://github.com/Love-Ash/archforge/blob/2ea22a78b5a886cfe6bd33f4b7458e8d7ccbf07e/examples/broken.pptx) · [수정본 PPT](https://github.com/Love-Ash/archforge/blob/2ea22a78b5a886cfe6bd33f4b7458e8d7ccbf07e/examples/fixed.pptx) · [Archforge 저장소](https://github.com/Love-Ash/archforge)

### <img src="docs/check-my-totals.png" width="36" align="absmiddle" alt=""> Check My Totals

> 주문표에서 세 행이 빠졌는데 왜 합계는 딱 200.20만 줄었어?

| 주문번호 | 원본 금액 | 수정본 금액 |
| :--- | ---: | ---: |
| A02 | 200.20 두 건 | 200.20 한 건 |
| A03 | 빈칸 | 행 삭제 |
| A05 | `oops` | 행 삭제 |
| 전체 합계 | 475.50 | 275.30 |

빈칸과 `oops`는 처음부터 합계에 들어가지 않았습니다. 차액 200.20은 `A02` 한 건과 일치합니다. 두 건의 주문번호가 같아도 실제로 두 번 주문했을 수 있으니, 행을 지우기 전에 주문 내역을 확인하세요.

Check My Totals로 납품 목록도 대조할 수 있습니다. 파일명만으로는 CSV에 어떤 열이 있는지 알 수 없으니, 필수 열까지 확인하려면 표의 첫 줄도 함께 보내세요.

[원본 CSV](https://github.com/Love-Ash/check-my-totals/blob/8be1cdd0205c933bb4bed5faeb63671d5011d5ad/practice/raw.csv) · [수정본 CSV](https://github.com/Love-Ash/check-my-totals/blob/8be1cdd0205c933bb4bed5faeb63671d5011d5ad/practice/candidate.csv) · [Check My Totals 저장소](https://github.com/Love-Ash/check-my-totals)

### <img src="docs/dont-just-agree.png" width="36" align="absmiddle" alt=""> Don't Just Agree

> 전체 좌석의 75%가 찼다고 했잖아. 작은 방은 10석 중 9석, 큰 방은 50석 중 30석이 찼는데 75%가 맞아?

전체 좌석의 65%가 찼습니다. 큰 방에 좌석이 다섯 배나 많아서, 좌석을 하나씩 셀 때와 방별 점유율을 평균할 때 답이 달라집니다.

| 무엇을 물었나 | 계산 | 답 |
| :--- | :--- | ---: |
| 전체 좌석 점유율 | 39 ÷ 60 | 65% |
| 방별 점유율의 평균 | (90% + 60%) ÷ 2 | 75% |

[예제 다섯 가지 더 보기](https://github.com/Love-Ash/dont-just-agree/blob/main/EXAMPLES.md) · [Don't Just Agree 저장소](https://github.com/Love-Ash/dont-just-agree)

## 설치 방법

사용하는 앱에 카탈로그를 한 번만 추가하면 됩니다. 세 플러그인 모두 MCP 서버 없이 쓸 수 있습니다.

### Codex

```sh
codex plugin marketplace add Love-Ash/minash-plugins
```

원하는 플러그인의 설치 명령을 복사해 실행하세요.

```sh
codex plugin add archforge@minash
```

```sh
codex plugin add check-my-totals@minash
```

```sh
codex plugin add dont-just-agree@minash
```

Check My Totals로 PC의 CSV나 TSV 파일을 비교하려면 Python 3.10 이상이 필요합니다. PPT 파일을 검사하려면 [Archforge CLI](#내-pc의-ppt-파일-검사)를 함께 설치하세요.

### Claude Code

```sh
claude plugin marketplace add Love-Ash/minash-plugins
```

원하는 플러그인의 설치 명령을 복사해 실행하세요.

```sh
claude plugin install archforge@minash
```

```sh
claude plugin install check-my-totals@minash
```

```sh
claude plugin install dont-just-agree@minash
```

Check My Totals를 쓸 때는 두 표에서 몇 행씩 복사해 채팅에 붙여 넣으세요. 주문번호를 가릴 때는 양쪽 표에서 같은 번호를 같은 별칭으로 바꿔 주세요. PPT 파일을 검사하려면 [Archforge CLI](#내-pc의-ppt-파일-검사)를 함께 설치하세요.

### 내 PC의 PPT 파일 검사

Codex나 Claude Code를 실행하는 환경에 [Archforge 1.0.0](https://pypi.org/project/archforge/1.0.0/)을 설치하면 `.pptx` 파일을 직접 검사할 수 있습니다.

```sh
python -m pip install archforge==1.0.0
archforge --version
```

### ChatGPT

ChatGPT 웹에서 `Plugins → Add ZIP file`을 선택하고 아래에서 받은 ZIP을 그대로 올리세요. 계정이나 조직 설정에 따라 메뉴가 보이지 않을 수 있습니다.

[Archforge](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/archforge.zip) · [Check My Totals](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/check-my-totals.zip) · [Don't Just Agree](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/dont-just-agree.zip)

웹에서는 채팅에 공유한 내용만 검토합니다. Archforge에는 슬라이드 이미지나 문구, 검사 보고서의 일부를 보내세요. 플러그인을 업데이트하려면 새 ZIP을 다시 올리면 됩니다.

---

<div align="center">

[버전과 소스 코드](docs/sources.md) · [ChatGPT 개인정보 안내](docs/chatgpt.md) · [문제 신고](https://github.com/Love-Ash/minash-plugins/issues) · [minash.ai](https://minash.ai)

</div>
