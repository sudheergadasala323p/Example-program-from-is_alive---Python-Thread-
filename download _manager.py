#Example program for is_alive() method by taking example as download manager

import threading 
import time

def download_file():
    print("Download started...")
    time.sleep(5)   # Here I'm Simulating the download time
    print("Download completed!")

t = threading.Thread(target=download_file)
t.start()

while t.is_alive():
    print("Downloading...")
    time.sleep(1)

print("You can now open the file.")




"""Expected output:

Download started...
Downloading...
Downloading...
Downloading...
Downloading...
Downloading...
Download completed!
You can now open the file.

"""
