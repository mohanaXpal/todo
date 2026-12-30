let password=document.getElementById("InputPassword1")
let confirmpassword=document.getElementById("exampleInputPassword1")
let form=document.getElementById("form")
password.addEventListener('input',function(e){
if (password.validity.valueMissing) {
   password.setCustomValidity("Plese enter your password!")
   
} else if(password.validity.tooShort){
   password.setCustomValidity("Password must contain at least 5 characters!")
   
}
else if(password.validity.tooLong){
   password.setCustomValidity("Password cannot exceed 8 characters!")
}
else{
   password.setCustomValidity("")
}})

function validpassword(){
if (password.value === confirmpassword.value) {
   confirmpassword.setCustomValidity("")
   
   
   
} else {
   confirmpassword.setCustomValidity("Passwords do not match!")
   confirmpassword.reportValidity()
}}


confirmpassword.addEventListener('input',validpassword)
