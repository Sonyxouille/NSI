def dec_bin(decimal:int)->list:
    lst = []
    for i in range(8):
        lst = [decimal % 2] + lst
        decimal //= 2
    return lst

def IP_bin(lst:list):
    liste = []
    for i in lst:
        liste.append(dec_bin(i))
    return liste

def bin_IP(lst):
    liste = []
    for i in lst:
        n = 0
        b = 7
        for j in i:
            if j == 1:
                n = n + 2**b
            else:
                pass
            b -= 1
        liste.append(n)
    return liste

print(dec_bin(4))
print(IP_bin([192, 168,20,1]))
print(bin_IP(IP_bin([192, 168,0,1])))