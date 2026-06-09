# Python task 1 - Read the RAM using Python
"""
import psutil
ram = psutil.virtual_memory()
print("Total RAM : ", round(ram.total/(1024**3),2), "GB")
print("Used RAM : ", round(ram.used/(1024**3),2), "GB")
print("Free RAM : ", round(ram.available/(1024**3),2), "GB")
"""


#RAM ke andar stored data ko access/read karna
import ctypes

n = ctypes.c_int(123)

addr = ctypes.addressof(n)
value = ctypes.cast(addr, ctypes.POINTER(ctypes.c_int)).contents.value

print("Address:", hex(addr))
print("Value:", value)