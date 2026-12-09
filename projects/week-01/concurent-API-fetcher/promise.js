const  promise=new Promise((resolve,reject)=>{
    const success=false;
    setTimeout(()=>{
        if(success)
        {
            resolve("Download completed");

        }
        else
        {
            reject(new Error("Download failed"));
        }
            
    },2000);
});
promise.then(result=>{
    console.log(result);
})
.catch(error=>{
    console.log(error.message);
}
).finally(()=>{
    console.log("Operation finished");
}
);
