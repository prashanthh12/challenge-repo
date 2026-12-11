import asyncio
import time
async def request(attempt):
    print("sending request")
    if attempt<2: 
        await asyncio.sleep(5)
    else:
        await asyncio.sleep(1)

    print("Request successfull")
    return {"success":True,"data":"OK"}
async def fetch_with_retry(retries=2): 
    for attempt in range(retries+1): 
        print(f"Attempt:{attempt+1}")
        try: 
            result=await asyncio.wait_for(request(attempt),timeout=2)
            return result
        except asyncio.TimeoutError:
            print("Request timed out")
            if attempt< retries:
                delay=2**attempt
                await asyncio.sleep(delay)
    return {"success":False,"error":"Maximun attempt reached"}                                                                          
async def main(): 
    start=time.perf_counter()
    result=await fetch_with_retry()
    print(result)
    print(f"Total time:{time.perf_counter()-start:.2f}")
if __name__=="__main__": 
    asyncio.run(main())