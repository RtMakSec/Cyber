ip = input("Enter an IP address: ")
mask = input("Enter a subnet mask (255.0.0.0, 255.255.0.0, 255.255.255.0): ")

if mask == "255.0.0.0":
    total = 16777216   # 2^24
elif mask == "255.255.0.0":
    total = 65536      # 2^16
elif mask == "255.255.255.0":
    total = 256        # 2^8
else:
    print("Mask not supported yet!")
    exit()

usable = total - 2

print("\n=== Subnet Info ===")
print("IP:", ip)
print("Mask:", mask)
print("Total addresses:", total)
print("Usable hosts:", usable)       