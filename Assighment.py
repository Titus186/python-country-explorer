
temperature_f = 35
packing_list = []

if temperature_f > 32:
        packing_list.append("sunscreen")
        packing_list.append("sunglasses")
        length =len(packing_list)

if temperature_f <= 32 and temperature_f >= 0:
        packing_list.append("Hoodie")
        packing_list.append("Rain boots")
        packing_list.append("umbrella")
if temperature_f < 0:
            packing_list.append("Coat")

print(f"at{temperature_f},I packed {length} items.")