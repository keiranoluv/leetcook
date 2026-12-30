class Solution {
public:
    int bulbSwitch(int n) {

        long long x = std::sqrt(n);

        while (x * x > n)
            --x;
        while ((x + 1) * (x + 1) <= n)
            ++x;

        return x;
    }
};