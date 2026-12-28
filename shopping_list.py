items =[]
items_1 = (input("enter your selected item : ")) 
items_2 = (input("enter your selected item : ")) 
items_3 = (input("enter your selected item : ")) 
items.append(items_1)
items.append(items_2)
items.append(items_3)
print(items)
print(len(items))
remove_item = (input("enter item that you wanted to delete : ")) 
if remove_item in items:
	items.remove(remove_item)
	print("item successfully deleted")
else:
	print("item not found")
print(items)
