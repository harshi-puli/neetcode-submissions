class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        # adjacency list: wildcard pattern -> words that match it
        # e.g. "h*t" -> ["hot", "hit", "hat"]
        pattern_to_words = collections.defaultdict(list)

        wordList.append(beginWord)
        for word in wordList:
            for i in range(len(word)):
                # wildcard pattern: word with one letter replaced by "*"
                pattern = word[:i] + "*" + word[i + 1 :]
                pattern_to_words[pattern].append(word)

        # BFS setup
        visited = set([beginWord])        # visited set, prevents revisiting words
        queue = deque([beginWord])        # BFS queue (frontier)
        steps = 1                         # BFS level / path length (counts words, not edges)

        while queue:
            # process one full BFS level at a time (level-order traversal)
            for _ in range(len(queue)):
                current_word = queue.popleft()

                if current_word == endWord:
                    return steps

                for i in range(len(current_word)):
                    pattern = current_word[:i] + "*" + current_word[i + 1 :]

                    # neighbors: words that differ from current_word by one letter
                    for neighbor_word in pattern_to_words[pattern]:
                        if neighbor_word not in visited:
                            visited.add(neighbor_word)
                            queue.append(neighbor_word)

            steps += 1  # finished a level, move one step further from beginWord

        return 0  # endWord unreachable