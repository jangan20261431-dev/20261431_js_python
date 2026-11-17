const box = document.getElementById("box");

// Let box listen for mouseover
box.addEventListener("dblclick", function () {
  box.innerHTML = "더블 클릭 되었습니다.";
});

// Let box listen for mouseout
box.addEventListener("click", function () {
  box.innerHTML = "클릭 되었습니다.";
});

box.addEventListener("mouseover", function () {
  box.innerHTML = "마우스가 오버";
});

box.addEventListener("mouseout", function () {
  box.innerHTML = "마우스 아웃";
});
