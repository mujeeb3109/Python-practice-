credentials = ("admin", "1234")
username = input("enter your username :-")
password = input("enter your password :-")
correct_user = credentials[0]
correct_pass =credentials[1]

if username == correct_user and password == correct_pass:
	print("Login Successfull") 
elif username == correct_user and password != correct_pass:
		print("Password Incorrect") 
elif username != correct_user and password == correct_pass:
			print("Username Incorrect")
else:
	print("Login Unsuccessfull")
