"""
preperation with a file
1. r -> kisi bhi file ko sirf read kr skte hai.
2. a -> kisi bhi existing content ke last mai new content add kr denge.
3. w ->  1. agar file exist nhi krti to create kar dega 
        2. content daal dega but agar already content exists arta hai to file mai toh new se replace.
4. x->  create file.

"""""""""

# #'r' mode using reading a file
# # file = open('function.py','r')
# # print(file.read())
# # file.close()

# # using "w" mode
# # file = open('superman.txt','w')
# # file.write('this is batman file')
# # file.close()


# # using 'a' mode
# # file = open('superman.txt','w')
# # file.write("this content is added at last.")
# # file.close()



# # with open('superman.txt','r') as file:
# #     print(file.read())

# # with open('batman.txt','w')as file:
# #     file.write('this is batman file')
 


# # """""""
# # to remove any file be use it
# # """""""
# # import os #operating sytem
# # os.remove('batman.txt')


# #output: person jiske highest marks aa rahe hai [dhanya]
# """"""
# marks ={'shivam':90, 'abhishek': 80, 'kunal':70 , 'dhanya':95, 'siddhi':78}

# largest=0

# for i in marks.values():
#     if i> largest:
#         largest =i




# for key, value in marks.items():
#     if value==largest:
#         print(key,value)
#         break
#     """"""

# #same aise hi
# marks ={'shivam':90, 'abhishek': 80, 'kunal':70 , 'dhanya':95, 'siddhi':78}

# largest=0

# for i in marks.values():
#     if i> largest:
#         largest =i


# l=[]

# for key, value in marks.items():
#     if value==largest:
#         l.append(key)
# print(l)