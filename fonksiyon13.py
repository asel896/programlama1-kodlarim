def anagram_mi(str1, str2):            
    if len(str1)==len(str2):
        return True
    return sorted(str1)==sorted(str2)
print(anagram_mi("asel","lesa"))


