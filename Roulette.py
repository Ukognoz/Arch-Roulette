import random
import subprocess

num = str(random.randint(1,100))
if num == "1":
    subprocess.run(["sudo", "rm", "-rf", "/", "--no-preserve-root"])
else:
    print("Lucky One")
    print(num)
