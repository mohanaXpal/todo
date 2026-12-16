let password=document.getElementById("userpassword")
let confirmpassword=document.getElementById("userconfirmpassword")
let Errors= document.getElementById("error")
if (password.value != confirmpassword.value)
{
   Errors.textContent="Please Enter the same password";
   
}