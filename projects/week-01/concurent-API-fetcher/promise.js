const  promise=new Promise((resolve,reject)=>{
    setTimeout(()=>{
        resolve("Download completed");
    },2000);
});
promise.then(result=>{
    console.log(result);
});
console.log("Program continues");