class Solution {
  public:
    int largest(vector<int> &arr) {
        
        int maxVal = arr[0];

        // Step 2: Compare with every other element
        for (int i = 1; i < arr.size(); i++) {
            if (arr[i] > maxVal) {
                maxVal = arr[i];
            }
        }

        // Step 3: Return the maximum value found
        return maxVal;
    }
};