// 부분수열의 합
// https://www.acmicpc.net/problem/1182

#include <cstddef>
#include <cstdint>
#include <iostream>
#include <vector>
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

void solution()
{
    using namespace std;

    i32 n, s;
    cin >> n >> s;

    vector<i32> seq(n);
    for (i32& val : seq)
    {
        cin >> val;
    }

    u32 total = 0;
    auto go = [&](this auto&& self, i32 pos, i32 sum) -> void
    {
        // 마지막 재귀 깊이에 들어오면
        if (pos == n)
        {
            // 부분수열의 합이 S인경우
            if (sum == s)
            {
                ++total;
            }
            return;
        }

        // 수열을 더한경우와 안 더한 경우를 체크
        self(pos + 1, sum);
        self(pos + 1, sum + seq[pos]);
    };

    go(0, 0);

    // S가 0인 경우, 아무것도 선택이 안된 경우를 제외
    if (s == 0)
    {
        --total;
    }

    std::println("{}", total);
}

int main()
{
    std::cin.tie(nullptr);
    std::ios::sync_with_stdio(false);

    solution();

    return 0;
}
