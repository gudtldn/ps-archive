// N과 M (4)
// https://www.acmicpc.net/problem/15652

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
    auto go = [&](this auto&& self, i32 pos, i32 start) -> void
    {
        // 모든 수열을 고른 경우
        if (pos == m)
        {
            for (i32 value : pick)
            {
                std::print("{} ", value + 1);
            }
            std::println();
            return;
        }

        for (i32 i = start; i < n; ++i)
        {
            pick[pos] = i;
            self(pos + 1, i);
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
