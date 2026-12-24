def word_reversal(s):
    l=s.split(" ")
    low=0
    high=len(l)-1
    while low<=high:
        l[low],l[high]=l[high],l[low]
        low+=1
        high-=1

    return " ".join(l)

print(word_reversal("I Love India"))