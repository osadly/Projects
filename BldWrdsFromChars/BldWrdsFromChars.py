from collections import Counter
from typing import Optional

# def build_words_satisfying_conditions_ex(word_groups: list[list[str]], indices: list[int]) -> list[list[str]]:
# """Return words from the word_groups that satisfy the conditions specified by indices."""
# if len(word_groups) != len(indices):
#     raise ValueError("The length of word_groups and indices must be the same.")

# (wrd_grp1, *wrds_grp2), (idx1, *idx2) = word_groups, indices

# result = []
# for wrd1 in wrd_grp1:
#     count=0
   
#     for group, index in zip(wrds_grp2, idx2):
#         if not isinstance(index, int) or index < 0:
#             raise ValueError("indices must be non-negative integers.")

#         if wrd2_grp[2][idx2] == wrd1[idx1]
#         #result.extend([word for word in group if len(word) == index])
#     return result

def build_words_satisfying_conditions(word_groups, indices):
    if len(word_groups) != 2 or len(indices) != 2:
        raise ValueError("word_groups and indices must each contain exactly two items.")

    (wrds_grp1, wrds_grp2), (idx1, idx2) = word_groups, indices

    return [[w1, w2] for w1 in wrds_grp1 if len(w1) > idx1
                     for w2 in wrds_grp2 if len(w2) > idx2
                     if w1[idx1] == w2[idx2]]

def build_words_from_characters_ex(characters: str, word_length: int, char_already_included: Optional [dict[int, str]] = None) -> list[str]:
    """Return constructible dictionary words matching zero-based fixed positions."""
    if not characters.isalpha() or word_length < 1: raise ValueError("Use only letters and a positive word length.")
    fixed = {position: character.casefold() for position, character in (char_already_included or {}).items()}
    if any(not isinstance(position, int) or position not in range(word_length) or len(character) != 1 or not character.isalpha() for position, character in fixed.items()): raise ValueError(f"Indexes must be from 0 to {word_length - 1}, with one letter per index.")
    available = Counter(characters.casefold())
    #with open(r"C:\Users\samwa\OneDrive - Metrolinx\!P\!Projects\!!DATA\English Words\words.txt", encoding="utf-8") as dictionary: 
    with open(r"C:\!!!PERSONAL_DATA\! Osama\GitHub\Projects\BldWrdsFromChars\English Words\words.txt", encoding="utf-8") as dictionary: 
        return sorted({
            word for line in dictionary 
            if len(word := line.strip().casefold()) == word_length 
            and word.isalpha() 
            and not (Counter(word) - available) 
            and all(word[position] == character for position, character in fixed.items())
            })


word_groups = []
grp7cs=build_words_from_characters_ex("mintesu", 7)
grp5cs=build_words_from_characters_ex("mintesu", 5)
grp4cs=build_words_from_characters_ex("mintesu", 4)
grp3cs=build_words_from_characters_ex("mintesu", 3)

#word_groups, indices = [grp7cs, grp5cs], [2,1]
#word_groups, indices = [grp7cs, grp5cs], [4,0]
#word_groups, indices = [grp7cs, grp4cs], [0,0]
word_groups, indices = [grp7cs, grp3cs], [5,2]
print(build_words_satisfying_conditions(word_groups, indices))

# print(build_words_from_characters_ex("acre", 4))
# print(build_words_from_characters_ex("acre", 4,{2:'e'}))
# print(build_words_from_characters_ex("acre", 4,{0:'a'}))
# print(build_words_from_characters_ex("acre", 4,{0:'a' , 2:'e'}))
# #print(build_words_from_characters("GTNIH", 4))