class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        char_map_s = {}
        char_map_t = {}

        for char in t:
            char_map_t[char] = 1 + char_map_t.get(char, 0)
        
        have = 0
        need = len(char_map_t)
        shortest_string = ""
        shortest_length = float("inf")
        left = 0

        
        for right in range(len(s)):

            char_map_s[s[right]] = 1 + char_map_s.get(s[right], 0)

            if s[right] in char_map_t:
                if char_map_t[s[right]] == char_map_s[s[right]]:
                    have += 1
            while have == need:
                current_length = right - left + 1
                if current_length < shortest_length:
                    shortest_length = current_length
                    shortest_string = s[left: right + 1]

                char = s[left]
                char_map_s[char] -= 1
                if char in char_map_t:
                    if char_map_s[char] < char_map_t[char]:
                        have -= 1
                left += 1


        return shortest_string


        


































        # if len(t) > len(s):
        #     return ""

        # # right = len(t) - 1
        # char_map_s = {}
        # char_map_t = {}
        # for char in t:
        #     char_map_t[char] = 1 + char_map_t.get(char, 0)
        
        # have = 0
        # need = len(char_map_t)
        # shortest_string = ""
        # shortest_length = float("inf")
        # left = 0

    
        # for right in range(len(s)):
        #     char = s[right]
        #     char_map_s[char] = 1 + char_map_s.get(char, 0)

        #     if char in char_map_t:
        #         if char_map_t[char] == char_map_s[char]:
        #             have += 1
            
        #     while have == need:
        #         current_length = right - left + 1
        #         if current_length < shortest_length:
        #             shortest_length = current_length
        #             shortest_string = s[left:right + 1]
                
        #         left_char = s[left]
        #         char_map_s[left_char] -= 1
        #         if left_char in char_map_t:
        #             if char_map_s[left_char] < char_map_t[left_char]:
        #                 have -= 1
        #         left += 1

        # return shortest_string
