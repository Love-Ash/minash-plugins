<div align="center">

<img src="docs/minash.png" alt="Minash Plugins" width="760">

### PPT와 숫자, AI 답변을 검토합니다

[Codex](#codex) · [Claude Code](#claude-code) · [ChatGPT](#chatgpt) · [English](README.md)

</div>

## 사용 예시

<details>
<summary><img src="docs/archforge.png" width="28" align="absmiddle" alt="">　<strong>Archforge</strong>　PPT 레이아웃 검사</summary>

파워포인트에서 경고 없이 열리는 슬라이드입니다. 배경에 묻힌 글자와 본문을 가로지르는 선을 Archforge가 어떻게 찾아내는지 보세요.

<p align="center"><img src="https://raw.githubusercontent.com/Love-Ash/archforge/2ea22a78b5a886cfe6bd33f4b7458e8d7ccbf07e/docs/assets/showcase-ko.gif" width="720" alt="예제 슬라이드에서 겹침과 대비 문제를 표시한 화면과 수정한 화면"></p>

[브라우저에서 바로 검사하기](https://love-ash.github.io/archforge/) · [저장소](https://github.com/Love-Ash/archforge)

</details>

<details>
<summary><img src="docs/check-my-totals.png" width="28" align="absmiddle" alt="">　<strong>Check My Totals</strong>　합계 차이 추적</summary>

주문표에서 세 행이 빠졌는데 왜 합계는 한 건만큼 줄었을까요? 금액 칸 하나는 비어 있었고 다른 하나에는 `oops`라고 적혀 있었습니다. 합계에서 빠진 건 두 번째 `A02` 행의 200.20뿐입니다.

<p align="center"><img src="https://raw.githubusercontent.com/Love-Ash/check-my-totals/8be1cdd0205c933bb4bed5faeb63671d5011d5ad/docs/assets/demo.gif" width="720" alt="일곱 행이 네 행으로 줄고 A02 한 행 때문에 합계가 200.20 감소한 주문표"></p>

[주문표 예제 보기](https://github.com/Love-Ash/check-my-totals/blob/main/README.ko.md) · [저장소](https://github.com/Love-Ash/check-my-totals)

</details>

<details>
<summary><img src="docs/dont-just-agree.png" width="28" align="absmiddle" alt="">　<strong>Don't Just Agree</strong>　답변의 근거 검토</summary>

> 전체 좌석의 75%가 찼다고 했는데, 작은 방은 10석 중 9석, 큰 방은 50석 중 30석이 찼어. 75%가 맞아?

75%는 두 방의 점유율을 평균한 값입니다. 전체 좌석을 기준으로 계산하면 60석 중 39석이니 65%입니다.

<p align="center"><img src="https://raw.githubusercontent.com/Love-Ash/dont-just-agree/41b3fc1d934f106fe27b629989e5e895eef5b130/docs/assets/demo.gif" width="720" alt="두 방의 좌석 60개 중 39개를 채운 모습"></p>

[검산 예제 다섯 가지](https://github.com/Love-Ash/dont-just-agree/blob/main/EXAMPLES.md) · [저장소](https://github.com/Love-Ash/dont-just-agree)

</details>

## 설치 방법

터미널에서 카탈로그를 한 번 추가한 뒤, 앱별 설치 명령을 펼쳐 원하는 플러그인만 설치하세요.

<details>
<summary>PPT 파일 검사에 필요한 Archforge 1.0.0</summary>

Codex와 Claude Code에서 PPT 파일을 직접 검사하려면 [Archforge 1.0.0](https://pypi.org/project/archforge/1.0.0/)을 별도로 설치하세요.

```sh
python -m pip install archforge==1.0.0
archforge --version
```

</details>

### Codex

```sh
codex plugin marketplace add Love-Ash/minash-plugins
```

<details>
<summary>Codex 플러그인 설치 명령</summary>

```sh
codex plugin add archforge@minash
```

```sh
codex plugin add check-my-totals@minash
```

```sh
codex plugin add dont-just-agree@minash
```

Check My Totals로 PC의 CSV나 TSV 파일을 비교하려면 Python 3.10 이상이 필요합니다.

</details>

### Claude Code

```sh
claude plugin marketplace add Love-Ash/minash-plugins
```

<details>
<summary>Claude Code 플러그인 설치 명령</summary>

```sh
claude plugin install archforge@minash
```

```sh
claude plugin install check-my-totals@minash
```

```sh
claude plugin install dont-just-agree@minash
```

Check My Totals는 채팅에 붙여 넣은 두 표를 비교합니다. 같은 ID는 양쪽 표에서 같은 별칭으로 바꿔 주세요.

</details>

### ChatGPT

ChatGPT 웹에서 `Plugins → Add ZIP file`을 선택하고 아래에서 받은 ZIP 파일을 그대로 올리세요. 계정이나 조직 설정에 따라 메뉴가 보이지 않을 수 있습니다.

[Archforge](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/archforge.zip) · [Check My Totals](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/check-my-totals.zip) · [Don't Just Agree](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/dont-just-agree.zip)

웹에서는 채팅에 올린 슬라이드 이미지, 표, 답변과 근거만 검토합니다. 업데이트하려면 새 ZIP을 다시 올리세요.

---

<div align="center">

[버전](docs/sources.md) · [개인정보](docs/chatgpt.md) · [문제 신고](https://github.com/Love-Ash/minash-plugins/issues) · [minash.ai](https://minash.ai)

</div>
