#宣告 list
print("...................1..............")
list_data = ['abcd',786, 2.23, 'John',70.2,786,786]
print(list_data)
tinylist = [123, 'joe']
print(tinylist)
print(list_data[0])
print(list_data[1:3])
print(list_data[2:])
print(list_data*2)
print(list_data+tinylist)
print("...............2..............")
#update
print(list_data)
list_data[2] = "aaaa"
print(list_data)
#delete 刪除
print(".................3 刪除...................")
print(list_data)
del list_data[1]
print(list_data)
#append 新增
print("................4新增 ................")
print(list_data)
list_data.append('dddd')
print(list_data)
#insert 插入
print("..................5 插入..............")
print(list_data)
list_data.insert(2,"eeee")
print(list_data)
# get elements走訪
print("............6 get elements 走訪.............")
print(list_data[2])
for e in list_data:
    print(e)

print("................6 長度..............")
print(len(list_data))

#長度
print(".............7 長度.............")
print(f"cout for 786:{list_data.count(786)}")



