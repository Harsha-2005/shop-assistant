def removal_counter(l):
    li=[]
    for i in l:
        if(i in li):
            pass
        else:
            li.append(i)

    return li

l=[3,1,3,2,1]
print(removal_counter(l))
    