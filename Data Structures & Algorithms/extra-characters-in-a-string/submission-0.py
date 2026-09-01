class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    def insert(self,word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.end = True
    def startsWith(self,prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        trie = Trie()
        n = len(s)
        dp = [0] * (n+1)
        for w in dictionary:
            trie.insert(w)
        
        for i in range(n-1,-1,-1):
            dp[i] = 1 + dp[i+1]
            curr = trie.root
            for j in range(i,n):
                if s[j] not in curr.children:
                    break
                curr = curr.children[s[j]]
                if curr.end:
                    dp[i] = min(dp[i],dp[j+1])
        return dp[0]