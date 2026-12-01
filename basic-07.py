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

