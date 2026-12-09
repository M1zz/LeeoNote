# 리이오의 연습장 · LeeoNote

> 배우면 기록하고, 기록하면 나눕니다.

iOS 개발자 Leeo의 작은 연습장입니다. 가르치는 일에 대해 오래 생각해온 것들, 곁에 두고 자주 읽는 책들, 막혀 있을 때 펼쳐 보는 노트, 직접 만들어 본 작은 도구들을 모아 둔 공간이에요.

🌐 **https://m1zz.github.io/LeeoNote/**

---

## 안에 무엇이 있나요

| 페이지 | 무엇이 적혀 있는지 |
| --- | --- |
| [프레임워크](https://m1zz.github.io/LeeoNote/framework.html) | 질문고리 학습, 혼자서도 팀에서도, 학습을 우연이 아니라 의도로 설계하는 프레임워크 |
| [AI학습](https://m1zz.github.io/LeeoNote/ai-learning.html) | 지형 · 경로 · 장비, AI를 마지막에 배치하는 학습 설계 (본편 + 부록 2편) |
| [학습설계](https://m1zz.github.io/LeeoNote/solo-learning.html) | 혼자 배우는 사람을 위한 4주 학습 경험 설계도 |
| [철학](https://m1zz.github.io/LeeoNote/philosophy.html) | 가르치는 일에 대해 오래 생각해온 글, 여는 글과 6편의 짧은 글 |
| [서재](https://m1zz.github.io/LeeoNote/library.html) | 주제별로 정리한 책꽂이 8개와 추천 도서 |
| [생각](https://m1zz.github.io/LeeoNote/thoughts.html) | 블로그 글 모음과 컨퍼런스 발표 영상 |
| [아카데미](https://m1zz.github.io/LeeoNote/academy.html) | 무료 강의 · 커리큘럼 지도 · YouTube 재생목록 |
| [도구](https://m1zz.github.io/LeeoNote/tools.html) | 직접 만든 웹 도구, iOS / macOS 앱들 |
| [코칭](https://m1zz.github.io/LeeoNote/coaching.html) | 1인 개발자를 위한 8주 완주 코칭, 멘토를 위한 멘토 코칭 |
| [편지함](https://m1zz.github.io/LeeoNote/mentoring.html) | 막혔을 때 가볍게 인사를 보내는 곳 |
| [혼자 만들기](https://m1zz.github.io/LeeoNote/join.html) | 첫 앱을 출시하려는 분을 위한 작은 길잡이 |
| [솔로 빌딩 노트](https://m1zz.github.io/LeeoNote/solo-builders/) | App Store 출시 체크리스트와 오래 만드는 일에 대한 메모 |

---

## 무드

종이/노트북 결. 베이지 톤 종이 배경 위에 손글씨 느낌 헤딩과 줄노트 분위기로, 빠르게 읽고 닫는 페이지가 아니라 천천히 펴 보는 노트가 되기를 바랐어요.

- 본문 폰트, Gowun Batang · Noto Serif KR
- 손글씨, Caveat · Gaegu
- 코드, JetBrains Mono

---

## 구조

```
.
├─ index.html              메인
├─ framework.html          질문고리 학습
├─ ai-learning.html        지형 · 경로 · 장비 (AI 학습 설계 소개)
├─ solo-learning.html      4주 학습 설계도
├─ philosophy.html         교육 철학 에세이
├─ library.html            책 서재
├─ thoughts.html           블로그 + 컨퍼런스
├─ academy.html            커리큘럼 + 무료 강의
├─ tools.html              만든 도구들
├─ apps/                   앱마다 문제 · 의도 · 풀이 (scripts/build-tools.py 가 data/apps.json 으로 만든다)
├─ coaching.html           코칭 (완주 코칭 · 멘토 코칭 고르기)
├─ coaching-finish.html    완주 코칭, 1인 개발자 8주
├─ coaching-mentor.html    멘토 코칭, 멘토 1:1 · 운영사 워크숍
├─ coaching-org.html       운영사 소개서 (인쇄 · PDF 저장용)
├─ mentoring.html          편지함
├─ join.html               혼자 만들기
├─ learning-design/        지형 · 경로 · 장비 원문 3종
│   ├─ index.html              본편, 세 단계 + 60분 워크시트
│   ├─ triangulation.html      부록 A · 삼각측량 (우선순위 · AI 위임 경계)
│   └─ yajang.html             부록 B · 야장 (템플릿 6 · 액티비티 10 · 워크숍)
├─ solo-builders/
│   ├─ index.html              솔로 빌딩 노트
│   ├─ app-store-checklist.html  App Store 출시 가이드
│   └─ monetization-worksheet.html  오래 만드는 일
├─ css/notebook.css        공통 스타일
├─ css/coaching.css        코칭 탭 스타일
├─ js/coaching-form.js     코칭 신청 폼 (메일 앱으로 보냄)
├─ sitemap.xml
└─ robots.txt
```

---

## 로컬에서 띄워 보기

```sh
python3 -m http.server 8000
# → http://localhost:8000
```

순수 정적 HTML/CSS만 사용합니다. 빌드 단계 없음.

---

## 어디서 찾을 수 있나요

- 🌐 사이트: <https://m1zz.github.io/LeeoNote/>
- ✉️ 이메일: leeo@kakao.com
- 📺 YouTube: [@Leeo25](https://www.youtube.com/@Leeo25)
- 📝 블로그: [leeo25.substack.com](https://leeo25.substack.com)
- 🐙 GitHub: [@M1zz](https://github.com/M1zz)

---

© 2026 Leeo
