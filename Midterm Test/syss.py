import sys

pagenum = int(sys.argv[1])
paperwidth = int(sys.argv[2])
fontsize = int(sys.argv[3])
discount_percentage = float(sys.argv[4])
BookPrice = (pagenum*20) + (paperwidth*15) + (fontsize *10)
money_saved = BookPrice * discount_percentage
final_price = BookPrice - money_saved

print(f"The original price is {BookPrice}")
print(f"The discounted price is {final_price}")