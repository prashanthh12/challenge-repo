function download(callback){
    console.log("Download Started");
    setTimeout(()=>{
        console.log("Download Completed");
        callback();
    },2000
    );
}
download(()=>{
    console.log("Opening download file");
});
console.log("Downloading other work");