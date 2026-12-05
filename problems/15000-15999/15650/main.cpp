// N과 M (2)
// https://www.acmicpc.net/problem/15650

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

    i32 n, m;
    cin >> n >> m;

    vector<i32> pick(m);

    // 핵심은 오름차순 정렬이기 때문에, 현재 선택한 숫자보다 다음 숫자가 작을 수 없다는걸 이용
    // start에 현재 고른 숫자의 다음 숫자를 받아서 사용
    auto go = [&](this auto&& self, i32 pos, i32 start) -> void
    {
        // 모든 수열을 고른 경우
        if (pos == m)
        {
            for (i32 value : pick)
            {
                std::print("{} ", value);
            }
            std::println();
            return;
        }

        for (i32 i = start; i < n; ++i)
        {
            pick[pos] = i + 1;
            self(pos + 1, i + 1); // 다음 자리를 현재 고른 숫자보다 큰 숫자를 선택
        }
    };

    go(0, 0);
}

int main()
{
    std::cin.tie(nullptr);
    std::ios::sync_with_stdio(false);

    solution();

    return 0;
}
