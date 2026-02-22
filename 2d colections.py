#
# grocries = ({"apple","orange","mango","pineapple"},
#             {"bringal","carrot","ladys finger",},
#             {"pizza","burger","briyani","shwarma"})
#
# for collections in grocries:
#     for food in collections:
#         print(food,end=" ")
#     print()

'''
o/p
orange mango apple pineapple
bringal carrot ladys finger
briyani pizza shwarma burger
'''


#       NUMBER PAD

num_pad = ((1,2,3),
           (4,5,6),
           (7,8,9),
           ("*",0,"#"))

for row in num_pad:
    for num in row:
        print(num,end=" ")
    print()

'''
o/p
1 2 3 
4 5 6 
7 8 9 
* 0 # 
'''