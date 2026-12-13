def counter(sentence):
    word=sentence.split()
    frequency={}

    for x in word:
        if x in frequency:
            frequency[x]+=1
        else:
            frequency[x]=1
    return(frequency)

sentence=input("enter a sentence:")


result=counter(sentence)
print(result)