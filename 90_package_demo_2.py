# import modules from package
# import world.asia.countries as ai  OR 
from world.asia import countries as ai

# import world.europe.countries as eu OR  
from world.europe import countries as eu 

# import world.south_america.countries as sa OR 
from world.south_america import countries as sa 

# import world.continent as cn OR 
from world import continent as cn 

#call function from modules 
print(cn.getcontinent())

print(ai.getCountries())

print(eu.getCountries())

print(sa.getCountries())

