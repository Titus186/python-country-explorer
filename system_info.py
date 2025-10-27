import psutil 
import time 
import sys 

print("script started running!")

print('command line arguments:',sys.argv)

#make sure user gives 2 numbers(interval and count)
if len(sys.argv) <3:
    print("usage: python3 system_info.py (interval) (count)")
    sys.exit()
    

interval = int(sys.argv[1]) #how many seconds between run's.
count = int(sys.argv[2]) #how many times to run.

counter = 0
while counter < count:
    counter += 1

    cpu = psutil.cpu_percent(interval = 0.5)
    mem = psutil.virtual_memory()
    

    print('\n=== SystemResource Report ===')
    print (f'cpu: {cpu:.1f}% | Memory: {mem:.1f}%')
    print('Disks:')


for disk in psutil.disk_partitions():
    usage = psutil.disk_usage(disk.mountpoint)
    print(f'{disk.device} - {usage.percent:.1f}% used ({usage.used // (1024**3)} GB/ {usage.total // (1024**3)} GB)')

time.sleep(interval)
        
