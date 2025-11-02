import qrcode
# here we take an upi id from user for eg: anujtiwari@hdfc
upi_id = input("Enter your upi id =")
phonepe_url = f'upi://pay?pa={upi_id}&pn=Recipent%20Name'
phonepe_qr = qrcode.make(phonepe_url)
#this part will generate an image of qr
phonepe_qr.show()

