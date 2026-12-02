class Solution {
public:
    string removeStars(string s) {
        std::string newS;
        for(char c: s) {
            if(c == '*') {
                newS.pop_back();
            } else {
                newS.push_back(c);
            }
        }
        return newS;

    }
};
