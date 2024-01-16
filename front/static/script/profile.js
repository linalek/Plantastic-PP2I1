const handlePwdVisible = () => {
    pwdInput = document.getElementById('password');
    pwdImg = document.getElementById('password-img');

    if (pwdInput.type == 'password') {
        pwdInput.type = 'text';
        pwdImg.src = 'front/static/img/view.png'
    }
    else {
        pwdInput.type = 'password';
        pwdImg.src = 'front/static/img/hide.png'
    }
}