cost_price=int(input("enter yhe C.P"))

selling_price=int(input("enter the S.P"))


if (selling_price > cost_price) :
    

    print(f"you are in profit{selling_price - cost_price}")

elif (selling_price ==cost_price) :
    print("no profit nor loss")

else :
    print(f"you are in loss{ cost_price-selling_price}")
    