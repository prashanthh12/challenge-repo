function sleep(seconds){
    return new Promise((resolve )=>setTimeout(resolve,seconds*1000));
}
async function fetchWithRetry(url,timeout=2000,retries=2){
    for(let attempt=0;attempt<=retries;attempt++){
        let status=null;
        try{
            console.log(`Attempt ${attempt+1}: ${url}`);
            const response=await fetch(url,{signal:AbortSignal.timeout(timeout)});
            status=response.status;
            if(!response.ok){
                throw new Error(`HTTP Error ${status}`);

            }
            const data=await response.json();
            return{
                url:url,
                status:status,
                success:true,
                data:data,
                error:null,
                attempts:attempt
            };
        }
        catch(error){
            if(error.name==="TimeoutError"){
                console.log(`Attempt ${attempt+1} timed out for url: ${url}`);
                if(attempt<retries){
                    const delay=2**attempt;
                    console.log(`Retrying in ${delay}ms...`);
                   
                    await sleep(delay);
                    continue;
                }
            }
            return{
                url,
                status,
                data:null,
                success:false,
                error:error.message,
                attempts:attempt+1
            };
        }
    }
}
async function main(){
    const url = "https://httpbin.org/delay/5";
    const start=performance.now();
    const result=await fetchWithRetry(url);
    console.log(result);
    const elapsed = (performance.now() - start) / 1000;
    console.log(`Total Time: ${elapsed.toFixed(2)}s`);
}
main().catch(console.error);