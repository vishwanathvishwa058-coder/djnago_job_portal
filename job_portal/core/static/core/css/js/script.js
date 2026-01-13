document.addEventListener('DOMContentLoaded', function() {
    console.log("Job Portal Loaded!");
    
    const form = document.querySelector('form');
    if(form){
        form.onsubmit = function() {
            alert("Submitting your application...");
        };
    }
});