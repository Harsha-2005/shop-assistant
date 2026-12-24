def vowel_counter(s):
    count=0
    for c in s:
        ch=c.lower()
        if ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u':
            count+=1

    return count

string=input("Enter the string: ")
print(f"Vowels Count in the given string is: {vowel_counter(string)}")
