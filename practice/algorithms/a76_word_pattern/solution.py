class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split(" ")
        # A one-to-one pairing needs as many words as letters. Check this first: zip would
        # otherwise stop at the shorter sequence and hide the extra letters or words.
        if len(words) != len(pattern):
            return False

        # Each letter's word and each word's letter so far. letter_to_word keeps every copy of a
        # letter on the same word; word_to_letter stops two letters from sharing a word.
        letter_to_word: dict[str, str] = {}
        word_to_letter: dict[str, str] = {}
        for letter, word in zip(pattern, words, strict=True):
            # .get(key, default) returns the default for a key seen for the first time, so a new
            # letter or a new word always agrees.
            if letter_to_word.get(letter, word) != word:
                return False  # this letter already stands for a different word
            if word_to_letter.get(word, letter) != letter:
                return False  # this word already belongs to a different letter
            letter_to_word[letter] = word
            word_to_letter[word] = letter

        # Every pair agreed with both dicts: a one-to-one correspondence.
        return True
