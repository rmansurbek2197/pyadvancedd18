class TrieNode:
    def __init__(self):
        self.children = {}
        self.weight = 0

class WeightedTrie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, weight):
        current = self.root
        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        current.weight = weight

    def search(self, word):
        current = self.root
        for char in word:
            if char not in current.children:
                return 0
            current = current.children[char]
        return current.weight

    def remove(self, word):
        def _remove(current, word, index):
            if index == len(word):
                if not current.children:
                    current.weight = 0
                return not current.children and not current.weight
            char = word[index]
            if char not in current.children:
                return False
            should_delete_current_node = _remove(current.children[char], word, index + 1)
            if should_delete_current_node:
                del current.children[char]
                return not current.children and not current.weight
            return False
        _remove(self.root, word, 0)

    def update(self, word, new_weight):
        current = self.root
        for char in word:
            if char not in current.children:
                return False
            current = current.children[char]
        current.weight = new_weight
        return True

trie = WeightedTrie()
trie.insert('apple', 5)
trie.insert('app', 3)
trie.insert('banana', 7)
print(trie.search('apple'))
print(trie.search('app'))
print(trie.search('banana'))
trie.remove('app')
print(trie.search('app'))
trie.update('banana', 10)
print(trie.search('banana'))