# Synchronous

import time
def orders():
    start=time.perf_counter() #perf_counter() is used to calculate the time taken
    print("Pizza making...")
    time.sleep(5) #wait time
    end=time.perf_counter()
    print(f"Pizza is ready!",end-start)
    print("Coffee making...")
    time.sleep(2)
    print(f"Coffee is ready!, and the your order is delivered within",time.perf_counter()-start)

orders()#calling the method

#Asynchronous programming using asyncio
import asyncio
import time

#Coroutine function - that can pause and resume
async def api_call(i):
    print(f"API {i} is fetching the data..")
    await asyncio.sleep(2)
    print(f"Data is fetched! for the api call {i}")

async def main():
    time1=time.perf_counter()
    await asyncio.gather(api_call(1),api_call(2),api_call(3))
    print(f"Total time taken:{time.perf_counter()-time1}")
asyncio.run(main()) #Starts an event loop, runs the main coroutine

#Note: 
#time.sleep() - Blocks the current thread
#await asyncio.sleep() - Pauses the coroutine and lets other tasks run  