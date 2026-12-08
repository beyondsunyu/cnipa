// 访问口令（改成你要的口令后 git push 生效）
var KEY = "2026";

function checkPw() {
  var v = document.getElementById('pwinput').value;
  if (v === KEY) {
    document.getElementById('pwlock').style.display = 'none';
  } else {
    alert('口令错误，请重试');
  }
}

function pwKey(e) {
  if (e.key === 'Enter') { checkPw(); }
}
