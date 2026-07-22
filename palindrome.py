st = "radar"
inverted_st = []
st_len = len(st)
for i in range(st_len):
    inverted_st.append(st[st_len-(i+1)])

print(''.join(inverted_st))
print(st == ''.join(inverted_st))
print(st == ''.join(st[::-1]))
print(st == ''.join(reversed(st)))
print(st[::-1])