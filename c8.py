count=0
for i in 'АБЕИКНТ':
    for i2 in 'АБЕИКНТ':
        for i3 in 'АБЕИКНТ':
            for i4 in 'АБЕИКНТ':
                for i5 in 'АБЕИКНТ':
                    for i6 in 'АБЕИКНТ':
                        for i7 in 'АБЕИКНТ':
                            s=i+i2+i3+i4+i5+i6+i7
                            if ((s.count('А')==1)and(s.count('Б')==1)and(s.count('Е')==1)and(s.count('И')==1)and(s.count('К')==1)and(s.count('Н')==1)and(s.count('Т')==1))and((s[-1]!='А')and(s[-1]!='Е')and(s[-1]!='И')):
                                count+=1
print(count)                                
