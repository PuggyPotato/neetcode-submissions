class Solution {
public:
    vector<int> getConcatenation(vector<int>& nums) {
        std::vector<int> numbers;
        for(int i =0; i < nums.size(); i++) {
            numbers.push_back(nums[i]);
        }
        for(int i =0; i < nums.size(); i++) {
            numbers.push_back(nums[i]);
        }
        return numbers;
    }
};