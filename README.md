# PS Archive

[BOJ 프로필](https://www.acmicpc.net/user/gudtldn)

[![Solved.ac profile](http://mazassumnida.wtf/api/v2/generate_badge?boj=gudtldn)](https://solved.ac/gudtldn)
![mazandi profile](http://mazandi.herokuapp.com/api?handle=gudtldn&theme=cold)

## 사용법

`.env`에 `SOLVEDAC_CLIENT_ID`, `SOLVEDAC_CLIENT_SECRET`을 넣고, 저장소 루트의 `.venv`에 `solve`를 설치해서 씁니다.
editable 설치라 `tools/solve`를 고치면 다시 설치하지 않아도 바로 반영됩니다.

```powershell
uv venv --prompt ps-archive                                           # 처음 한 번
uv pip install -e tools/solve --group tools/solve/pyproject.toml:dev  # 처음 한 번 (의존성이 바뀌면 다시)
.\.venv\Scripts\Activate.ps1                                          # Git Bash: source .venv/Scripts/activate
```

`solve`는 전역에 설치하지 않으므로 venv를 활성화한 셸에서만 실행됩니다.

```sh
solve new 1000            # 문제 폴더·예제·시작 코드 만들기 (언어는 목록에서 고르고, 에디터로 바로 엶. 끄려면 -E)
solve new 1000 -l py,rs   # 언어를 바로 지정 (python/py, rust/rs, cpp/c++, kotlin/kt, asm)
solve test 1000           # 폴더에 있는 모든 언어로 tests/ 실행
solve test 1000 -l rs -v  # 한 언어만, 생략 없는 diff와 stderr까지 표시 (WA diff·RTE 원인은 기본으로 표시)
solve test --all          # 전체 문제 테스트, 실패만 표시
solve done 1000           # 상태를 solved로
solve sync                # solved.ac에서 티어·태그 갱신 + README 다시 만들기
solve sync --offline      # API 없이 README만 다시 만들기
solve resolve 28955       # BOJ 번호가 solved.ac에서 몇 번인지 확인
```

- 번호는 solved.ac 번호(`19917b`)와 BOJ 번호 모두 됩니다.
- 반례는 `tests/`에 `N.in`, `N.out`을 추가하면 같이 실행됩니다.
- 문제 폴더: `problems/01000-01999/1000/` (`meta.json`, `tests/`, `main.*`)

<!-- solve:start -->
<!-- 이 구역은 `solve sync`가 생성합니다. 직접 고치면 덮어써집니다. -->

## 통계

전체 135문제 · 해결 131 · 푸는 중 4

언어: py 75 · rs 62 · cpp 43 · asm 3 · kt 1

| 티어 | 문제 수 |
| --- | ---: |
| Bronze | 62 |
| Silver | 46 |
| Gold | 25 |
| Platinum | 2 |

## 푸는 중인 문제

| 번호 | 제목 | 티어 | 태그 | 풀이 | 상태 |
| ---: | --- | :---: | --- | --- | :---: |
| [1026](https://www.acmicpc.net/problem/1026) | [보물](problems/01000-01999/1026) | <img src="https://static.solved.ac/tier_small/7.svg" alt="Silver IV" height="16"> | 그리디, 수학, 정렬 | [rs](problems/01000-01999/1026/main.rs) | 🚧 |
| [2749](https://www.acmicpc.net/problem/2749) | [피보나치 수 3](problems/02000-02999/2749) | <img src="https://static.solved.ac/tier_small/14.svg" alt="Gold II" height="16"> | 분할 정복을 이용한 거듭제곱, 수학, 피사노 주기 | [rs](problems/02000-02999/2749/main.rs) | 🚧 |
| [15650](https://www.acmicpc.net/problem/15650) | [N과 M (2)](problems/15000-15999/15650) | <img src="https://static.solved.ac/tier_small/8.svg" alt="Silver III" height="16"> | 백트래킹 | [cpp](problems/15000-15999/15650/main.cpp) | 🚧 |
| [16947](https://www.acmicpc.net/problem/16947) | [서울 지하철 2호선](problems/16000-16999/16947) | <img src="https://static.solved.ac/tier_small/13.svg" alt="Gold III" height="16"> | 너비 우선 탐색, 깊이 우선 탐색, 그래프, 그래프 탐색 | [py](problems/16000-16999/16947/main.py) [rs](problems/16000-16999/16947/main.rs) | 🚧 |

[전체 문제 목록](problems/)
<!-- solve:end -->
