# Using Logical Operators

milk_ounces = 12
cereal_scoops = 4
bowl_capacity = 5

# Using 'and' to ensure All requirements are met
ready_to_serve = (milk_ounces >= 8) and (cereal_scoops >= 3) and (bowl_capacity >= cereal_scoops)
print(ready_to_serve)

#Using 'or' to check alternate options
can_use_alternate_bowl = (bowl_capacity > 10) or (cereal_scoops <=3)
# evaluates to False because bowl_capacity is 5 (5>= 10 is False) and cereal_scoops is 4 (4 <= 3 is False)
print(can_use_alternate_bowl)

is_milk_fresh = True
is_cereal_fresh = False
can_serve = is_milk_fresh and is_cereal_fresh
print(can_serve)

# Use of Parenthesis () can Override Precedence

cereal_scoops = 3
milk_ounces = 12
# Parenthesis force the addition to occur first
average_volume = (cereal_scoops + milk_ounces)/4
# (3 + 12)/4 = 3.75
print(average_volume)
print(2+3*4)
print((2+3)*4)


