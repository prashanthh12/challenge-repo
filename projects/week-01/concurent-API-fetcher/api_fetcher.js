const validUrls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/users/1",
    "https://jsonplaceholder.typicode.com/todos/1",
    "https://jsonplaceholder.typicode.com/comments/1",
    "https://jsonplaceholder.typicode.com/albums/1"
];

const failingUrl =
    "https://jsonplaceholder.typicode.com/posts/999999999";

const slowUrl =
    "https://httpbin.org/delay/5";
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
                attempts:attempt+1
            };
        }
        catch(error){
            if(error.name==="TimeoutError"){
                console.log(`Attempt ${attempt+1} timed out for url: ${url}`);
                if(attempt<retries){
                    const delay=2**attempt;
                    console.log(`Retrying in ${delay}s...`);
                   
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
async function sequential(urls){
    const start=performance.now();
    const results=[];
    for(const url of urls){
        const result=await fetchWithRetry(url);
        results.push(result);
    }
    return{
        results:results,
        time:(performance.now()-start)/1000

    };

}
async function concurrent(urls){
    const start=performance.now();
    const tasks=urls.map(url=>fetchWithRetry(url));
    const results=await Promise.all(tasks);
    return{
        results:results,
        time:(performance.now()-start)/1000
    };

}
function displayResults(results){
    let success=0;
    let failed=0;
    for(const item of results)
    {
        if(item.success)
        {
            console.log(`[SUCCESS] status: ${item.status} | Attempts: ${item.attempts} | URL: ${item.url}`);
            success++;
        }
        else{
            console.log(`[FAILED] status: ${item.status} | Attempts: ${item.attempts}|  URL: ${item.url} | Error: ${item.error}`);
            failed++;
        }
    }
    console.log(`\nTotal Requests: ${results.length}`);
    console.log(`Successful: ${success}`);
    console.log(`Failed: ${failed}`);
}
async function benchmark(){
    console.log("--- PERFORMANCE BENCHMARK ---");

    console.log("\n[Sequential Execution]");
    const seqdata=await sequential(validUrls);

    console.log("\n[Concurrent Execution]");
    const concdata=await concurrent(validUrls);

    console.log("\n--- Sequential Results ---");
    displayResults(seqdata.results);


    console.log("\n--- Concurrent Results ---");
    displayResults(concdata.results);

    const speedup = seqdata.time / concdata.time;
    const timeReduction = ((seqdata.time - concdata.time) / seqdata.time) * 100;

    console.log("\n--- Performance Metrics ---");
    console.log(`Sequential Time: ${seqdata.time.toFixed(2)}s`);
    console.log(`Concurrent Time: ${concdata.time.toFixed(2)}s`);
    console.log(`Speedup: ${speedup.toFixed(2)}x`);
    console.log(`Time Reduction: ${timeReduction.toFixed(2)}%`);
}
async function relaibilitytest(){
    console.log("\n--- RELIABILITY TEST ---");
    const testUrls=[...validUrls,failingUrl,slowUrl];
    const testData = await concurrent(testUrls);

    console.log("\n--- Reliability Results ---");
    displayResults(testData.results);
    console.log(`Total Execution Time: ${testData.time.toFixed(2)}s`);
}
async function main() {
    await benchmark();
    await relaibilitytest();
   
}

main().catch(console.error);