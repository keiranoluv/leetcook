// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

class Solution {
public:
    int firstBadVersion(int n) {
        int L = 1;
        int R = n;

        while (L < R) {
            int mid = L + (R - L) / 2; //(L+R)/2 overflow

            if (isBadVersion(mid)) {
                R = mid;
            } else {
                L = mid + 1;
            }
        }

        return L;
    }
};