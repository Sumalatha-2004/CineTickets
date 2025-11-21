    let seconds = 60;
    let countdownEl = document.getElementById("countdown");
    let resendBtn = document.getElementById("resend-btn");
    let timerText = document.getElementById("timer");

    let timer = setInterval(() => {
        seconds--;
        countdownEl.innerText = seconds;

        if (seconds <= 0) {
            clearInterval(timer);
            timerText.innerText = "You can now resend the OTP.";
            resendBtn.disabled = false;
        }
    }, 1000);