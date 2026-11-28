count=0
for i in 'АЕЛПРЬ':
    for i2 in 'АЕЛПРЬ':
        for i3 in 'АЕЛПРЬ':
            for i4 in 'АЕЛПРЬ':
                for i5 in 'АЕЛПРЬ':
                    for i6 in 'АЕЛПРЬ':
                        s=i+i2+i3+i4+i5+i6
                        count+=1
                        if (count%2==1)and(s[0]!='А')and(s[0]!='Л')and(s.count('П')>=2):
                            print(count)
                            exit()
                        
    
