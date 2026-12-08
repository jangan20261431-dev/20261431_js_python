const check = document.querySelector("#shippingInfo");

check.addEventListener("change", function () {
  const shippingName = document.querySelector("#shippingName");
  const shippingTel = document.querySelector("#shippingTel");
  const shippingAddr = document.querySelector("#shippingAddr");

  if (check.checked) {
    shippingName.value = document.querySelector("#billingName").value;
    shippingTel.value = document.querySelector("#billingTel").value;
    shippingAddr.value = document.querySelector("#billingAddr").value;
  } else {
    shippingName.value = "";
    shippingTel.value = "";
    shippingAddr.value = "";
  }
});