// 카드 놓기
// https://www.acmicpc.net/problem/5568

#include <cstddef>
#include <cstdint>
#include <iostream>
#include <set>
#include <string>
#include <print>

using i8 = std::int8_t;
using u8 = std::uint8_t;
using i16 = std::int16_t;
using u16 = std::uint16_t;
using i32 = std::int32_t;
using u32 = std::uint32_t;
using i64 = std::int64_t;
using u64 = std::uint64_t;

using f32 = float;
using f64 = double;

using isize = std::ptrdiff_t;
using usize = std::size_t;

using namespace std;

/**
 * 문제의 목표
 * n개의 카드중에서, 임의의 k장을 선택해서 만들 수 있는 서로 다른 정수의 개수를 구하기
 */

i32 n, k;         // n: 카드 개수, k: 선택한 카드 개수
i32 card[10];     // 입력받은 카드 (max 10)
i32 pick[4];      // pos번째로 놓은 카드의 번호 (자물쇠의 num[], max 4)
bool used[10];    // i번 카드를 썼는지 (숫자가 아니라 카드 기준)
set<string> made; // 만든 정수들, 중복은 자동 제거

void go(i32 pos)
{
    if (pos == k) // k장을 모두 선택한 경우
    {
        string s;
        for (i32 j = 0; j < k; ++j)
        {
            s += to_string(card[pick[j]]); // 놓은 순서대로 이어붙이기
        }
        made.insert(s);
        return;
    }
    for (i32 i = 0; i < n; ++i) // 후보 = 카드 번호 0 ~ n-1
    {
        if (used[i]) // 이미 사용중인 카드는 제외
        {
            continue;
        }
        used[i] = true;  // 현재 선택된 카드를 사용중으로 변경
        pick[pos] = i;   // 카드 선택
        go(pos + 1);     // pos 다음 순번부터 재귀적으로 구함
        used[i] = false; // 다음 탐색을 위해 다시 미사용으로 변경
    }
}

void solution()
{
    cin >> n >> k;
    for (i32 i = 0; i < n; ++i) cin >> card[i];
    go(0);
    println("{}", made.size());
}

int main()
{
    std::cin.tie(nullptr);
    std::ios::sync_with_stdio(false);

    solution();

    return 0;
}
