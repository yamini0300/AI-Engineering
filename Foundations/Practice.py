# #synchronous program
import time
def make_coffee():
    print("Coffee making..")
    time.sleep(3)
    print("Coffee is ready!")
def make_toast():
    print("Toast making..")
    time.sleep(2)
    print("Toast is ready!")
def boil_egg():
    print("Egg is Boiling..")
    time.sleep(4)
    print("Boiled egg is ready!")

Start_time=time.perf_counter()
make_coffee()
make_toast()
boil_egg()

print("Total execution time:",time.perf_counter()-Start_time)

# #Converting sync to async pgm
import asyncio
import time
async def make_coffee():
    print("Coffee making..")
    await asyncio.sleep(3)
    print("Coffee is ready!")
async def make_toast():
    print("Toast making..")
    await asyncio.sleep(2)
    print("Toast is ready!")
async def boil_egg():
    print("Egg is Boiling..")
    await asyncio.sleep(4)
    print("Boiled egg is ready!")

async def main():
    Start_time=time.perf_counter()
    await asyncio.gather(make_coffee(), make_toast(), boil_egg())
    print(f"Total execution time: {round(time.perf_counter()-Start_time,3)}")
# asyncio.run(main())


# #Task - 4
import time
import asyncio

async def download_file():
    print("Downloading file...")
    await asyncio.sleep(5)
    print("Download completed!")

async def fetch_api():
    print("Fetching API data...")
    await asyncio.sleep(2)
    print("API data fetched!")

async def read_database():
    print("Reading database...")
    await asyncio.sleep(3)
    print("Database reading completed!")

async def main():
    start=time.perf_counter()
    await asyncio.gather(download_file(),fetch_api(),read_database())
    print(f"Total execution time: {round(time.perf_counter()-start,2)}")

asyncio.run(main())


# # Task 5
import time
import asyncio
async def fetch_customers():
    print("Fetching customers..")
    await asyncio.sleep(3)
    customers=[{"customer_id": 101, "name": "Yamini"},
    {"customer_id": 102, "name": "Alex"}]
    return customers
async def fetch_orders():
    print("Fetching orders..")
    await asyncio.sleep(5)
    orders=[{"order_id": 1001, "customer_id": 101, "amount": 500},
    {"order_id": 1002, "customer_id": 102, "amount": 750}]
    return orders
async def fetch_products():
    print("Fetching product..")
    products=[{"product_id": 1, "product_name": "Laptop"},
    {"product_id": 2, "product_name": "Mouse"}]
    await asyncio.sleep(2)
    return products

async def main():
    start=time.perf_counter()
    customers,orders,products=await asyncio.gather(fetch_customers(),fetch_orders(),fetch_products())
    print(f"Total execution time:{round(time.perf_counter()-start,2)}")
    combined_data = {"customers": customers,"orders": orders,"products": products}
    print(combined_data)
asyncio.run(main())

#Semaphore
import asyncio
import time
sem = asyncio.Semaphore(2)
async def fetch_data(task_id):
    async with sem:
        print(f"Task {task_id} started")
        await asyncio.sleep(2)
        print(f"Task {task_id} completed")
async def main():
    start=time.perf_counter()
    tasks = [fetch_data(i) for i in range(1, 7)]
    await asyncio.gather(*tasks)
    print(f"Total time taken: {round(time.perf_counter()-start,2)}")
asyncio.run(main())