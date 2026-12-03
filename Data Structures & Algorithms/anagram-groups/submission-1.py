class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        word_hold = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in word_hold:
                word_hold[key] = []
            word_hold[key].append(word)
        return list(word_hold.values())

                

            
            