count=0
for i in 'АВЕКРТ':
    for i2 in 'АВЕКРТ':
        for i3 in 'АВЕКРТ':
            for i4 in 'АВЕКРТ':
                for i5 in 'АВЕКРТ':
                    s=i+i2+i3+i4+i5
                    count+=1
                    if (count%2==0)and(s[0]!='А')and(s[0]!='В')and(s[0]!='Е')and(s.count('Т')>=1):
                        print(s,count)
                        exit()
