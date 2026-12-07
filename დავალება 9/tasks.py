products = [
    {"cola": 
     {"price": 1.5, "quantity": 10}},

    {"fanta":
      {"price": 2.5, "quantity": 5}},

    {"snickers": 
     {"price": 3.5, "quantity": 12}},

    {"water": 
     {"price": 4.5, "quantity": 8}},

    {"beer":
      {"price": 6.5, "quantity": 5}}
]


for product in products:
    for name in product:
        print(name)


total = sum(info["price"] * info["quantity"]
            for product in products
            for info in product.values())
print("ჯამი",total)  

#task N2
def upper_and_convert(text):
    upper_count = 0
    for ch in text:
        if ch.isupper():
            upper_count += 1
    return upper_count, text.upper()


user_text = input("შეიყვანეთ ტექსტი: ")
count, result = upper_and_convert(user_text)

print(f"დიდი ასოების რაოდენობა: {count}")
print(f"ტექსტი მაღალ რეგისტრში: {result}")


#task N3
def camel_to_snake(name):
    result = ""
    for i in range(len(name)):
        ch = name[i]
        if ch.isupper() and i != 0:
            result += "_"
        result += ch.lower()
    return result


print(camel_to_snake("firstName"))           
print(camel_to_snake("name"))                
print(camel_to_snake("secondName"))  
print(camel_to_snake("lastName"))            
