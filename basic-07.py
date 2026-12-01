# 建立 Dictionary 字典
print("...............Dictionary 字典 1...............")
dict1 = {"name":"John","code":5734, 'dept':"sale"}
print(dict1)
#再新增
dict1['one'] = "this is one"
print(dict1)
print("................Dictionary 字典 2...........")
dict2 = {}
dict2['one'] = 'one'
dict2[2] = 'two'
print(dict2)
print("........取值...........")
print(dict1['code'])
print(dict2['one'])
#print(dict1['sample']) #error
print(dict1.get('sample'))#不存在，預設為None
print(dict1.get('sample','No'))#不存在，指定為No

print("..........修改..............")
print(dict1)
dict1['name'] = 'Bill'
print(dict1)
print("..........刪除........")
print(dict1)
del dict1['name']
print(dict1)
print("........走訪 取key，藉由key產生value...")
for key in dict1:
    #print(key)
    #print(dict1[key])
    print(f"{key}->{dict1[key]}")
    print("........使用item() ........")
    for item in dict1.items():
        #print(item)
        print(f"{item[0]}->{item[1]}")
    print("........使用item() 2 ........")
    for key, value in dict1.items():
        print(f"{key}->{value}")
