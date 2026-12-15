var now = new Date(); // 현재 날짜 가져오기
var firstDay = new Date("2004-08-08"); // 첫 번째 날짜 설정
var toNow = now.getTime(); // 현재 날짜를 밀리초로 변환
var toFirst = firstDay.getTime(); // 첫 번째 날짜를 밀리초로 변환
var passedTime = toNow - toFirst; // 첫 번째 날짜부터 현재까지의 경과 시간 계산
var passedDays = Math.round(passedTime / (24 * 60 * 60 * 1000)); // 경과 시간을 일 단위로 변환
document.querySelector("#accent").innerText = passedDays + "일"; //
document.querySelector("#sdate").innerText = firstDay.getFullYear() + "년 " + (firstDay.getMonth() + 1) + "월 " + firstDay.getDate() + "일"; // 첫 번째 날짜 표시

calcdate(100) // 100일 후 날짜 계산
calcdate(200) // 200일 후 날짜 계산
calcdate(365) // 365일 후 날짜 계산
calcdate(500) // 500일 후 날짜 계산
calcdate(700) // 700일 후 날짜 계산
calcdate(1000) // 1000일 후 날짜 계산

function calcdate(days) {
    var future = toFirst + (days * 1000 * 60 * 60 * 24); // 100일 후 날짜 계산
    var someday = new Date(future); // 100일 후 날짜 객체 생성
    var year = someday.getFullYear(); // 년도 가져오기
    var month = someday.getMonth() + 1; // 월 가져오기 (0부터 시작하므로 +1)
    var date = someday.getDate(); // 일 가져오기
    document.querySelector("#date" + days).innerText = year + "년 " + month + "월 " + date + "일";
}