#Task 1
#list of products
products=['oil','lentils','dryfruits','beuty_products','stationary','soaps']
print(products)

#tuple for one product
sample_product=('almond',500,'dryfruits')
print(sample_product)

#second last product from list
print(products[-2])

#added 2 new products
products.append('dairy_products')
products.append('cloths')
print(products)

#update value of tuple
prod_list =list(sample_product)
prod_list[1]=700
print(tuple(prod_list))

#Task2
#category set from list
categories_set=set((products))
print(categories_set)

#check duplicate are ignored
categories_set.add('soaps')
print(categories_set)

#check category exist
print('cloths' in categories_set)

#list with duplicate category
list_duplicate=['oil','soaps','cloths','oil','soaps']
print(list_duplicate)
#convert list in set 
check_set = set(list_duplicate)
print(check_set)

#Task3
#create dictionary with prices
price_dict={
    'refined_oil':1000,
    'detol':100,
    'dal':150,
    'makhana':300,
    'aloe_gel':90.5,
    'brush':35
}

#add new product
price_dict['bag']=450
print(price_dict)

#update price of product
price_dict['dal']=350
print(price_dict)

#remove element and return none if not exist
price_dict.pop('aloe_gel',None)
print(price_dict)

#avarage of all products price
total_sum=sum(price_dict.values())
count_val= len(price_dict)
avg_price =total_sum/count_val
print(avg_price)

#get max price in dictionary
print(max(price_dict.values()))

#get min price in dictionary
print(min(price_dict.values()))

#Task4
#list of tuple 
catlog=[('refined_oil',1000,'oil'),('detol',100,'soap'),('dal',150,'lentils'),('makhana',300,'dryfruits'),('brush',35,'other'),('bag',450,'stationary'),('santoor',50,'soap'),('himalaya',36,'soap')]
print(catlog)

#new dictionary using list catlog
category_to_products =dict((w,k) for k,v,w in catlog)
print(category_to_products)

#find category with maximum no of product
flat = [item for inner_tuple in catlog for item in inner_tuple]
max_element = max(set(flat),key=flat.count)
print(max_element)