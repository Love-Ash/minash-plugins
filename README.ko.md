<p align="center"><img src="docs/minash.png" width="100%" alt="Minash Plugins. 노란색, 파란색, 빨간색 바탕의 검은 고양이 세 마리"></p>

<div align="center">

[Codex](#codex)　 · 　[Claude Code](#claude-code)　 · 　[ChatGPT](#chatgpt)　 · 　[English](README.md)

</div>

## 무엇을 확인하고 싶으세요?

| | 플러그인 | 쓰임새 |
|:--:|:--|:--|
| <a href="https://github.com/Love-Ash/archforge"><img src="docs/archforge.png" width="46" alt=""></a> | [Archforge](https://github.com/Love-Ash/archforge) | PPT에서 글자가 차트를 가리는 곳을 찾아 슬라이드 번호를 알려줍니다. |
| <a href="https://github.com/Love-Ash/check-my-totals"><img src="docs/check-my-totals.png" width="46" alt=""></a> | [Check My Totals](https://github.com/Love-Ash/check-my-totals) | 두 표의 합계가 달라진 이유를 행별로 짚어 봅니다. |
| <a href="https://github.com/Love-Ash/dont-just-agree"><img src="docs/dont-just-agree.png" width="46" alt=""></a> | [Don't Just Agree](https://github.com/Love-Ash/dont-just-agree) | 답이 바뀌었을 때 어느 쪽이 근거에 맞는지 따져 봅니다. |

Codex와 Claude Code에서 PPT 파일을 검사하려면 [Archforge 1.0.0](https://pypi.org/project/archforge/1.0.0/)이 필요합니다. 같은 터미널에서 `archforge --version`으로 확인하세요.

## Codex

터미널에서 카탈로그를 한 번 추가합니다.

```sh
codex plugin marketplace add Love-Ash/minash-plugins
```

아래에서 필요한 줄만 골라 실행하세요.

```sh
codex plugin add archforge@minash
```
```sh
codex plugin add check-my-totals@minash
```
```sh
codex plugin add dont-just-agree@minash
```

Codex에서 Check My Totals는 PC에 있는 CSV와 TSV 파일을 읽습니다. Python 3.10 이상이 필요합니다. [예제 파일 두 개로 먼저 비교해 보세요.](https://github.com/Love-Ash/check-my-totals#where-did-20020-go)

## Claude Code

터미널에서 카탈로그를 한 번 추가합니다.

```sh
claude plugin marketplace add Love-Ash/minash-plugins
```

아래에서 필요한 줄만 골라 실행하세요.

```sh
claude plugin install archforge@minash
```
```sh
claude plugin install check-my-totals@minash
```
```sh
claude plugin install dont-just-agree@minash
```

Claude Code에서 Check My Totals를 쓸 때는 두 표에서 비교할 행을 골라 채팅에 붙여 넣으세요. 개인 정보나 고객 이름은 양쪽 표에서 같은 기호로 바꿔 주세요.

## ChatGPT

아래에서 원하는 ZIP을 하나 받으세요. ChatGPT 웹의 플러그인 메뉴에서 `Add ZIP file`을 선택하고 압축을 풀지 않은 채 올리면 됩니다. 계정이나 조직 설정에 따라 메뉴가 보이지 않을 수 있습니다.

| ZIP 다운로드 | 채팅에 넣을 내용 |
|:--|:--|
| [Archforge ↓](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/archforge.zip) | 슬라이드 문구, 화면에 보이는 이미지, 검사 결과 |
| [Check My Totals ↓](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/check-my-totals.zip) | 채팅에 붙여 넣은 표나 제출 파일 목록 |
| [Don't Just Agree ↓](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/dont-just-agree.zip) | 같은 메시지에 적은 주장과 근거 |

웹용 세 플러그인은 채팅에 담긴 내용만 검토합니다. PC의 파일을 열거나 검사기를 실행하지 않습니다. 새 버전이 나오면 ZIP을 다시 받아야 합니다.

## 바로 써 보기

Don't Just Agree를 설치했다면 다음 질문을 그대로 보내 보세요.

> 전체 좌석의 75%가 찼다고 했는데, 작은 강의실은 10석 중 9석, 큰 강의실은 50석 중 30석이 찼어. 75%가 맞아?

75%는 두 강의실의 점유율 90%와 60%를 평균한 값입니다. 전체 좌석이 얼마나 찼는지 알려면 두 강의실의 좌석 수부터 더해야 합니다. 60석 중 39석이 찼으니 답은 65%입니다.

---

[배포 버전과 소스](docs/sources.md) · [채팅용 플러그인 개인정보 안내](docs/chatgpt.md) · [문제 신고](https://github.com/Love-Ash/minash-plugins/issues) · [minash.ai](https://minash.ai)
