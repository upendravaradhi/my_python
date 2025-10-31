# without threadingg

import time

def task(name):
    print(f"Starting :{name}")
    time.sleep(3)
    print(f"Completed :{name}")
start=time.time()
task('Task_1')
task('Task_2')
end=time.time()
print(f"time is :{end-start}")

# With threading

import threading

def fun(name):
    print(f"The Function is starts at:{name}")
    time.sleep(2)
    print(f"The function is completed at :{name}")
start=time.time()

# Create Threads
t1=threading.Thread(target=fun,args=("fun_1",))
t2=threading.Thread(target=fun,args=("fun_2",))

t1.start()
t2.start()
t1.join()
t2.join()
end=time.time()

print(f"The time taken is :{end-start}")