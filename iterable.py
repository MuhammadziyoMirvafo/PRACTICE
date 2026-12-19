# print("=== Iterable objects and Range ===")

# # iterable objects  > string, dict, tuple, list, map, filter, range .....

# text = "MIT"
# for letter in text:
#     print(f"the letter: {letter}")

#     # for (o'zimiz yozamiz) in text (ozgaruvchi) :


# range_obj = range(5)
# print("range obj:", range_obj)
# for ele in range_obj:
#     print(f"the element: {ele}")


# print("=== dictionary ===")
# # # Dictionary = Json object   / dictionarylarni json formatda hosil qilamiz.

# person = {"name": "Adam", "age": 25, "single": True}
# # amaliyotda ko'proq shu usuldan foydalaniladi.
person_obj = dict(name="Adam", age=25, single=True)
# print(f"the person: {person}")
# print(f"the person: {person_obj}")

# # name = person_obj["name"]       # dictionary ichidagi qiymatni olish
# # print("name:", name)

# # name2 = person_obj["hobby"]     # dict da yo'q qiymat so'ralsa error chiqaradi.
# # print("name2:", name2)

# # pythonda dict bila keladigan maxsus methodlar bor. shulardan "get" bilan "name" qiymatini olib ko'ramiz

# # bu yerda qiymat kiritsa ham yuqoridagi qiymatni chiqaradi.
# name = person_obj.get("name")

# # bunda none chiqaradi, chunki hech qayerda qiymat yo'q.
# # hobby = person_obj.get("hobby")
# # print("hobby:", hobby)

# # bunda o'zim qiymat qo'shib qo'ydim, shu qiymatni chiqaradi.
# hobby = person_obj.get("hobby", "soccer")
# # bunda o'zim qiymat qo'shib qo'ydim, shu qiymatni chiqaradi. nechi qo'ysa shuni beradi.
# balance = person_obj.get("balance", 440)
# hobby = person_obj.get("hobby", "chess")

# print(f"name: {name}, hobby: {hobby} and balance: {balance}")


# # dict ni iterate qilamiz
# for key in person_obj:                # bu yerda key larni olib beradi
#     print(f"the key: {key}")


# # "single" keyni o'chirish. keylar tarkibida bundan keyin single chiqmaydi
# del person_obj["single"]
# for key in person_obj:
#     print(f"key2: {key}")


# quyidagi ikkala usulda ham keyni olish mumkin.

for key in person_obj:
    print(f"object's key: {key} and value: {person_obj[key]}")

for key in person_obj:
    print(f"object's key: {key} and value: {person_obj.get(key)}")
