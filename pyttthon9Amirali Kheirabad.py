item_price=float(input('قيمت کالا را وارد کنيد'))
aid_amount=float(input("مبلغ پرداخت شده توسط مشتري را وارد کنيد"))
difference=paid_amount-item_price
if difference>0:
    print(f"مبلغ باقي مانده براي بازگشت به مشتري:[difference]")
elif difference<0
 print(f"مبلغ مورد نياز براي تکميل پرداخت:[abs(difference)]")
else:
    print("مبلغ دقيقا پرداخت شده است")
    
