from machine import Pin
from ds1302 import DS1302

ds = DS1302(Pin(26),Pin(27),Pin(28))

#ds.date_time() # returns the current datetime.
ds.date_time([2026, 11, 27, 6, 12, 41, 1])


#print(ds.hour()) # returns hour.
print(ds.date_time())
#ds.second(10) # set second to 10