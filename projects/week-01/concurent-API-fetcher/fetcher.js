async function fetchData(url){
    const response=await fetch(url);
    if(!response.ok)
    {
        throw new Error(`HTTP:${response.status}`);
    }
    const data=await response.json();
    return data;
}
async function main(){
    const result=await fetchData("https://jsonplaceholder.typicode.com/posts/1");
    console.log(result);
}
main();