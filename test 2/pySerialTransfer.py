from pySerialTransfer import pySerialTransfer as txfer

# Initialize the serial connection
link = txfer.SerialTransfer("COM4")
link.open()

# Get an integer from the user
a = int(input("step motor 1"))



# Send the integer
link.tx_obj(a)
link.send()