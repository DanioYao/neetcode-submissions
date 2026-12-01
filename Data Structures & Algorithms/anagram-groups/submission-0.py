class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        word_lst = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in word_lst:
                word_lst[key] = []
            word_lst[key].append(word)
        return list(word_lst.values())