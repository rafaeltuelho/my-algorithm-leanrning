x = 121
st = str(x)
len_st = len(st)

print(len_st)
st_num = str(x)
inverted_st_num = []
pos = 0
len_num = len(st_num)
if len_num > 1:
    while pos < len_num:
        inverted_st_num.append(st_num[len_num-pos-1])
        pos = pos + 1
    
    print(st_num == ''.join(inverted_st_num))