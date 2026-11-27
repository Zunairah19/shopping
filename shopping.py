shoes_name = input("Enter the name of the shoes: ")
shoes_price = float(input("Enter the price of the shoes: "))
clothes_name = input("Enter the name of the clothes: ")
clothes_price = float(input("Enter the price of the clothes: "))
speaker_name = input("enter the name of speaker:")
speaker_price = float(input("enter price for speaker:"))
total_price = shoes_price + clothes_price + speaker_price
print("You have purchased:", shoes_name,"/", speaker_name, "and", clothes_name)
print("Total price:", total_price)
