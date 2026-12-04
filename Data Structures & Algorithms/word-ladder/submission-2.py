class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        wordList.append(beginWord)
        pattern_matches = defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1 :]
                pattern_matches[pattern].append(word)
        
        visited = set()

        q = deque([beginWord])
        steps = 1

        while q:
            for _ in range(len(q)):
                current_word = q.popleft()

                if current_word == endWord:
                    return steps
                
                for i in range(len(current_word)):
                    pattern = current_word[:i] + "*" + current_word[i+1:]

                    for neighbor_word in pattern_matches[pattern]:
                        if neighbor_word not in visited:
                            q.append(neighbor_word)
                            visited.add(neighbor_word)
            
            steps += 1

        return 0