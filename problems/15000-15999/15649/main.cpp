// N과 M (1)
// https://www.acmicpc.net/problem/15649

#include <cstddef>
#include <cstdint>
#include <iostream>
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
    
    // 1부터 N까지 자연수 중에서 중복 없이 M개를 고른 수열
    i32 n, m;
    cin >> n >> m;

    auto go = [&](this auto&& self, i32 pos) -> void
    {

    };

    go(0);

    // code here
}

int main()
{
    std::cin.tie(nullptr);
    std::ios::sync_with_stdio(false);

    solution();

    return 0;
}
