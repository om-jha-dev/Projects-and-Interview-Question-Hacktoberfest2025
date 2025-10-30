def palindromePairs(words):
    def is_palindrome(s):
        return s == s[::-1]
    
    word_dict = {word: i for i, word in enumerate(words)}
    result = []
    
    for i, word in enumerate(words):
        for j in range(len(word) + 1):
            prefix = word[:j]
            suffix = word[j:]
            
            if is_palindrome(prefix):
                back = suffix[::-1]
                if back != word and back in word_dict:
                    result.append([word_dict[back], i])
            
            if j != len(word) and is_palindrome(suffix):
                back = prefix[::-1]
                if back != word and back in word_dict:
                    result.append([i, word_dict[back]])
    
    return result
