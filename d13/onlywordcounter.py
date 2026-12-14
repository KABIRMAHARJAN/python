def word_counter(sentence):
    word=sentence.split()
    return len(word)


sentence=input("enter senteance: ")
a=word_counter(sentence)
print("The number of word in sentence is ",a)