from pyscript import document, display

#String Data Type 
restaurant_name="Tastes of China"
owner="Kevin Ayson"

#Int Data Type
year_since= 145

# FLoat Data Type 
tax_rate= 0.08

#Float Data Type 
delivery= True 
dine_in= True
TakeOut= False

#List Data Type
product_name= [
    "Sweet and Sour Pork",
    "Kung Pao Chicken",
    "Mapo Tofu",
    "Peking Duck",
    "Chow Mein",
    "Dim Sum",
    "Hot and Sour Soup",
    "Spring Rolls"
]

#Tuple Data Type
business_hours= ("5:00AM", "7:00PM")

#Dictionary Data Type
menu= {
    "Sweet and Sour Pork": 350,
    "Kung Pao Chicken": 300,
    "Mapo Tofu": 250,
    "Peking Duck": 500,
    "Chow Mein": 200,
    "Dim Sum": 180,
    "Hot and Sour Soup": 150,
    "Spring Rolls": 100
}

#Se Data Type 
common_allergens= {"egg", "soy", "gluten"}

display (restaurant_name, target="name1")
display (f"Owner: {owner}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target ="heading1")

display(product_name[0], target="prod1")
display(f"P{menu [product_name[0]]:.2f}", target="price1")

display(product_name[1], target="prod2")
display(f"P{menu [product_name[1]]:.2f}", target="price2")

display(product_name[2], target="prod3")
display(f"P{menu [product_name[2]]:.2f}", target="price3")

display(product_name[3], target="prod4")
display(f"P{menu [product_name[3]]:.2f}", target="price4")

display(product_name[4], target="prod5")
display(f"P{menu [product_name[4]]:.2f}", target="price5")

display(product_name[5], target="prod6")
display(f"P{menu [product_name[5]]:.2f}", target="price6")

display(product_name[6], target="prod7")
display(f"P{menu [product_name[6]]:.2f}", target="price7")

display(product_name[7], target="prod8")
display(f"P{menu [product_name[7]]:.2f}", target="price8")
