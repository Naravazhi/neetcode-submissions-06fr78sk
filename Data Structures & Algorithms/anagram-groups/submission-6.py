class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []

        # hashmap with sorted string as key and list of strings as value
        classify = defaultdict(list)

        for string in strs:
            sorted_string = "".join(sorted(string))
            if sorted_string in classify:
                classify[sorted_string].append(string)
            else:
                classify[sorted_string] = [string]


        for key, value in classify.items():
            res.append(value)

        return res


        
        
































        # ans = []

        # hashmap = {}

        # for string in strs:
        #     key = sorted(string)
        #     key = "".join(key)
        #     if key in hashmap:
        #         hashmap[key].append(string)
        #     else:
        #         hashmap[key] = [string]
            
        # # for x in hashmap.items():
        # #     ans.append(list(x))
        # for key, value in hashmap.items():
        #     ans.append(value)

        # return ans