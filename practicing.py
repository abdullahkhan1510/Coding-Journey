def is_anagram(text1,text2):
    text1_freq = {}
    for letter in text1:
        if letter in text1_freq:
            text1_freq[letter] += 1
        else:
            text1_freq[letter] = 1
    text2_freq = {}
    for letter in text2:
            if letter in text2_freq:
                text2_freq[letter] += 1
            else:
                text2_freq[letter] = 1
    correct = False
    for letter in text1:
         if letter in text2_freq:
              if text2_freq[letter] == text1_freq[letter]:
                   correct = True
              else:
                   correct = False
    if correct:
         return True
    else:
         return False
              
              
print(is_anagram("ab","bc")) 