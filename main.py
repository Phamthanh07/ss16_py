# split
log_entry = "2026-06-01 INFO User Logged in successfully"

parts = log_entry.split(" ", 4)

print(f"parts: {parts}")
# join
user = ["NAM","THÀNH","THẢO","NHƯ","NHI","GIANG"]

user_word = " dz ".join(user)
print(user_word)
# replace

text = "one fish,two fish,three fish,four fish"
new_text = text.replace("fish","dog",3)

print(new_text)

# format_map()
temp = "{name} live in {city}"
dic = {"name" : "Thành","city" : "TPHCM"}

new_dic = temp.format_map(dic)
print(new_dic)


# =====================================================================


# Các phương thức nâng cao làm việc với List
# List Comprehension

# Lọc ra các số chẵn từ một danh sách và tính bình phương của chúng
numbers = [1, 2, 3, 4, 5, 6]

even_square = [item ** 2 for item in numbers if item % 2 == 0]

print(even_square)
