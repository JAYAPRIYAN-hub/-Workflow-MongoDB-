import pandas as pd

products = [
    ("Electronics", "Samsung", "Plastic", "Black", "128GB", 15999, "AMOLED display; 5000mAh battery"),
    ("Electronics", "Apple", "Aluminium", "Silver", "256GB", 79900, "Retina display; A-series chip"),
    ("Electronics", "Sony", "Plastic", "Black", "1TB", 54999, "Noise cancellation; Bluetooth"),
    ("Electronics", "Dell", "Aluminium", "Grey", "16GB RAM", 62999, "Backlit keyboard; SSD storage"),
    ("Electronics", "HP", "Plastic", "Silver", "8GB RAM", 45999, "Full HD display; SSD storage"),
    ("Electronics", "Lenovo", "Plastic", "Blue", "16GB RAM", 57999, "IPS display; lightweight design"),
    ("Electronics", "Boat", "Plastic", "Black", "Standard", 1999, "Wireless connectivity; built-in microphone"),
    ("Electronics", "JBL", "Plastic", "Blue", "Standard", 3499, "Portable design; deep bass"),
    ("Electronics", "Canon", "Plastic", "Black", "24MP", 42999, "Optical zoom; image stabilisation"),
    ("Electronics", "Logitech", "Plastic", "White", "Standard", 1299, "Wireless connection; ergonomic design"),
    ("Clothing", "Nike", "Cotton", "Black", "M", 1999, "Round neck; regular fit"),
    ("Clothing", "Adidas", "Cotton", "Blue", "L", 2499, "Soft fabric; printed design"),
    ("Clothing", "Puma", "Polyester", "Red", "M", 1799, "Moisture control; lightweight fabric"),
    ("Clothing", "Levis", "Denim", "Blue", "32", 2999, "Button closure; slim fit"),
    ("Clothing", "Allen Solly", "Cotton", "White", "L", 1899, "Formal design; full sleeves"),
    ("Clothing", "Peter England", "Cotton", "Grey", "M", 1599, "Collar neck; regular fit"),
    ("Clothing", "Roadster", "Denim", "Black", "30", 2199, "Five pockets; casual style"),
    ("Clothing", "H&M", "Linen", "Beige", "L", 2299, "Breathable fabric; relaxed fit"),
    ("Clothing", "Zara", "Cotton", "Green", "M", 2799, "Button front; modern design"),
    ("Clothing", "Van Heusen", "Cotton", "Navy", "XL", 2599, "Slim fit; formal style"),
    ("Footwear", "Nike", "Mesh", "White", "UK 8", 4999, "Cushioned sole; lace-up closure"),
    ("Footwear", "Adidas", "Mesh", "Black", "UK 9", 4599, "Rubber outsole; running design"),
    ("Footwear", "Puma", "Synthetic", "Red", "UK 7", 3299, "Lightweight construction; flexible sole"),
    ("Footwear", "Reebok", "Mesh", "Grey", "UK 8", 3799, "Breathable upper; cushioned footbed"),
    ("Footwear", "Bata", "Leather", "Brown", "UK 9", 2499, "Slip-on style; durable sole"),
    ("Footwear", "Skechers", "Mesh", "Blue", "UK 8", 5999, "Memory foam; flexible outsole"),
    ("Footwear", "Campus", "Synthetic", "Black", "UK 7", 1499, "Lightweight sole; lace-up design"),
    ("Footwear", "Woodland", "Leather", "Tan", "UK 10", 4299, "Rugged outsole; lace-up closure"),
    ("Footwear", "Crocs", "EVA", "Green", "UK 8", 2999, "Ventilation holes; slip-on design"),
    ("Footwear", "Red Tape", "Synthetic", "White", "UK 9", 2799, "Padded collar; rubber sole"),
    ("Home Appliances", "LG", "Steel", "Silver", "260L", 28999, "Frost-free cooling; multiple shelves"),
    ("Home Appliances", "Samsung", "Steel", "Black", "253L", 31999, "Digital inverter; frost-free cooling"),
    ("Home Appliances", "Whirlpool", "Plastic", "White", "7.5kg", 18999, "Multiple wash modes; digital display"),
    ("Home Appliances", "IFB", "Steel", "Silver", "6.5kg", 22999, "Front loading; multiple wash programs"),
    ("Home Appliances", "Philips", "Plastic", "Black", "4L", 6999, "Digital controls; adjustable temperature"),
    ("Home Appliances", "Prestige", "Steel", "Black", "5L", 4999, "Stainless steel body; safety lock"),
    ("Home Appliances", "Bajaj", "Plastic", "White", "2000W", 2199, "Adjustable thermostat; overheat protection"),
    ("Home Appliances", "Havells", "Plastic", "Blue", "15L", 8999, "Temperature control; insulated tank"),
    ("Home Appliances", "Panasonic", "Steel", "Silver", "25L", 11999, "Multiple cooking modes; digital timer"),
    ("Home Appliances", "Eureka Forbes", "Plastic", "White", "7L", 9999, "Water filtration; storage tank"),
    ("Furniture", "IKEA", "Wood", "Brown", "Standard", 5999, "Flat packed; storage shelf"),
    ("Furniture", "Godrej", "Engineered Wood", "White", "3 Door", 12999, "Multiple shelves; hanging space"),
    ("Furniture", "Nilkamal", "Plastic", "Blue", "Standard", 899, "Stackable design; lightweight"),
    ("Furniture", "Wakefit", "Foam", "Grey", "Queen", 11999, "High density foam; removable cover"),
    ("Furniture", "Urban Ladder", "Wood", "Walnut", "Standard", 8999, "Solid wood legs; smooth finish"),
    ("Furniture", "Durian", "Wood", "Brown", "3 Seater", 34999, "Fabric upholstery; cushioned seating"),
    ("Furniture", "Home Centre", "Metal", "Black", "Standard", 2999, "Powder coated frame; compact design"),
    ("Furniture", "Pepperfry", "Engineered Wood", "Oak", "Standard", 7499, "Open storage; modern design"),
    ("Furniture", "Sleepyhead", "Foam", "Blue", "Queen", 13999, "Foam construction; washable cover"),
    ("Furniture", "Zuari", "Wood", "Natural", "Standard", 4599, "Study surface; storage drawer"),
    ("Accessories", "Fossil", "Stainless Steel", "Black", "Standard", 8999, "Quartz movement; adjustable strap"),
    ("Accessories", "Casio", "Resin", "Black", "Standard", 2499, "Digital display; water resistance"),
    ("Accessories", "Titan", "Stainless Steel", "Silver", "Standard", 3999, "Analog display; metal strap"),
    ("Accessories", "Wildcraft", "Polyester", "Blue", "30L", 1999, "Multiple compartments; padded straps"),
    ("Accessories", "American Tourister", "Polyester", "Red", "55cm", 3499, "Wheeled design; zip closure"),
    ("Accessories", "Skybags", "Polyester", "Black", "25L", 1499, "Laptop compartment; adjustable straps"),
    ("Accessories", "Ray-Ban", "Plastic", "Brown", "Standard", 6999, "UV protection; full rim frame"),
    ("Accessories", "Fastrack", "Silicone", "Green", "Standard", 1799, "Digital display; adjustable strap"),
    ("Accessories", "Lavie", "Faux Leather", "Pink", "Standard", 2299, "Zip closure; inner compartments"),
    ("Accessories", "American Tourister", "Polycarbonate", "Navy", "Cabin", 4999, "Hard shell; spinner wheels"),
]

columns = ["product_id", "category", "brand", "material", "color", "size", "price", "features"]

rows = [
    [f"P{i:03d}", *product]
    for i, product in enumerate(products, start=1)
]

df = pd.DataFrame(rows, columns=columns)
df.to_csv("data/products.csv", index=False)

print(f"Dataset created successfully: {len(df)} products")
print(df.head())
