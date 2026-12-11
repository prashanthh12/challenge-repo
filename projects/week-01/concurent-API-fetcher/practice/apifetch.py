import httpx
import asyncio
import time
import json
urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/users/1",
    "https://jsonplaceholder.typicode.com/todos/1",
    "https://jsonplaceholder.typicode.com/comments/1",
    "https://jsonplaceholder.typicode.com/albums/1",
    "https://jsonplaceholder.typicode.com/posts/999999999",
    "https://httpbin.org/delay/5"
]
async def fetch(client,url,timeout=2.0,retries=2): 
    for attempt in range(retries+1):
        try:
            print(f"Request Started{url} {attempt+1}")   
            response=await client.get(url,timeout=timeout)
            response.raise_for_status()
            data=response.json()
            print(f"Request Completed{url}")
            return {
                "url":url,
                "status":response.status_code,
                "success":True,
                "data":data,
                "error":None,
                "attempts": retries + 1
            
            }
        except httpx.TimeoutException as e:
            if attempt<retries:
                delay=2**attempt
                await asyncio.sleep(delay)

        except httpx.HTTPStatusError as e: 
            print("HTTP Error:", e.response.status_code)
            return {
                "url": url,
                "status": e.response.status_code,
                "success":False,
                "data": None,
                "error":str(e),
                "attempts":retries+1
            }
        except httpx.RequestError as e:
            print("HTTP Request Error",e)
            return {
                "url": url,
                "status": None,
                "success":False,
                "data": None,
            "error":str(e),
            "attempts": retries + 1
            }
        except json.JSONDecodeError as e:
            print(f"Invalid JSON form {url}: {e}")
            return{
                "url":url,
                "status":response.status_code,
                "success":False,
                "data":None,
                "error":str(e),
                "attempts": retries + 1
            }
    return{
                    "url":url,
                    "status":None,
                    "success":False,
                    "data": None,
                    "error":f"Timed out after {retries+1} attempts",
                    "attempts": retries + 1
    
                }

async def sequential(): 
    start=time.perf_counter()
    results=[]
    async with httpx.AsyncClient() as client: 
        for url in urls: 
            result=await fetch(client,url)
            results.append(result)
    return results,time.perf_counter()-start
async def concurent(): 
    start=time.perf_counter()
    async with httpx.AsyncClient() as client: 
        tasks=[fetch(client,url)for url in urls]
        result=await asyncio.gather(*tasks)
    return result,time.perf_counter()-start
def display_res(results): 
        success=0
        failed=0
        for result in results: 
             if result["success"]: 
                  print(f"[SUCCESS-{result['status']}] {result['url']} {result['attempts']}")
                  success+=1
             else:
                  print(f"[FAILED-{result['status']}] {result['url']} {result['error']}")
                  failed+=1
        print(f"Total Requests: {len(results)}")
        print(f"Successful: {success}")
        print(f"Failed: {failed}")
                

             
async def main(): 
    print("---Running Sequential requests---")
    seq_res,seq_time=await sequential()
    print("---Running Concurent requests---")
    conc_fetch,conc_time=await concurent()
    print("---Summary---")
    print(f"Sequential Time:{seq_time:.2f}s")
    display_res(seq_res)
    

    print(f"Concurent Time:{conc_time:.2f}s")
    print(f"Concurent Results:")
    display_res(conc_fetch)
    



    speedup=seq_time/conc_time
    print(f"Speedup:{speedup:.2f}x")
if __name__=="__main__": 
    asyncio.run(main())
