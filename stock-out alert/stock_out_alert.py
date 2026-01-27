stock = [15,3,0,22,8,1]

for position, i in enumerate(stock):
    if i == 0:
        print(f'position {position}: Out of stock')
    elif i < 5:
        print(f' position {position}: Restock Immediately')