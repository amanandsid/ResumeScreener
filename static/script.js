async function submitData(){

    const response = await fetch("/analyze",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({

            input_folder:document.getElementById("inputFolder").value,

            output_folder:document.getElementById("outputFolder").value,

            job_description:document.getElementById("jobDescription").value
        })
    });
 const data = await response.json();

   console.log(data)
    if(response.ok){
        document.getElementById("status").innerHTML =
            data.message;
        document.getElementById("inputFolder").value="";
        document.getElementById("outputFolder").value="";
        document.getElementById("jobDescription").value="";
    }
    else{
        document.getElementById("status").innerHTML =
            "Error: " + data.detail;
    }
}