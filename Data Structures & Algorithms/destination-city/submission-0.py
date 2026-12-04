class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        hashmap = {}

        for val in paths:
            hashmap[val[0]] = False

            if val[1] in hashmap and hashmap[val[1]] == False:
                continue
            else:
                hashmap[val[1]] = True

        for key, value in hashmap.items():
            if value == True:
                return key

        return ""
            
