<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Teachers' Day Message Card</title>
    <style>
        /* Simplified and corrected CSS from original file. */
        body {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            min-height: 100vh;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            font-family: 'Georgia', serif;
            display: flex;
            justify-content: center;
            align-items: center;
            overflow-x: hidden;
        }

        .container {
            perspective: 1000px;
            position: relative;
        }

        .envelope { width: 400px; height: 280px; position: relative; cursor: pointer; transition: transform 0.3s ease; }
        .envelope:hover { transform: scale(1.03); }
        .envelope-back { width: 100%; height: 100%; background: linear-gradient(135deg, #F5E6D3 0%, #E8D5B7 100%); border-radius: 15px; box-shadow: 0 15px 40px rgba(0,0,0,0.25); position: relative; overflow: hidden; border: 3px solid #D4AF37; }
        .envelope-front { position: absolute; top: 0; left: 0; width: 100%; height: 50%; background: linear-gradient(135deg, #E6D3B7, #C8B99C); transform-origin: top center; transition: transform 0.8s ease; border-radius: 15px 15px 0 0; z-index: 2; border: 3px solid #D4AF37; border-bottom: none; }
        .envelope.open .envelope-front { transform: rotateX(-180deg); }
        .envelope-seal { position: absolute; top: 45%; left: 50%; transform: translate(-50%, -50%); width: 70px; height: 70px; background: radial-gradient(circle, #FFD700 0%, #FFA500 50%); border-radius: 50%; display:flex; align-items:center; justify-content:center; font-size:28px; z-index:3; border:4px solid #B8860B; }
        .envelope.open .envelope-seal { opacity: 0; transform: translate(-50%, -50%) scale(0); }

        .message-card { position: absolute; top: 10px; left: 10px; right: 10px; bottom: 10px; background: linear-gradient(135deg, #FFF8DC, #F5F5DC); border-radius: 8px; padding: 20px; opacity: 0; transform: translateY(20px); transition: all 0.6s ease 0.2s; overflow-y:auto; }
        .envelope.open .message-card { opacity: 1; transform: translateY(0); }
        .message-header { text-align:center; color:#8B4513; margin-bottom:12px; }
        .message-content { color:#654321; line-height:1.6; font-size:14px; text-align:center; }
        .question-section { text-align:center; margin-top:12px; }
        .answer-buttons { display:flex; justify-content:center; gap:12px; margin-top:8px; }
        .btn { padding:10px 18px; border:none; border-radius:20px; font-weight:bold; cursor:pointer; box-shadow:0 4px 12px rgba(0,0,0,0.15); }
        .btn-yes { background: linear-gradient(45deg,#32CD32,#228B22); color:#fff; }
        .btn-no { background: linear-gradient(45deg,#FF6347,#DC143C); color:#fff; }
        .btn:hover { transform: translateY(-2px); }

        .celebration { position: fixed; top:0; left:0; width:100%; height:100%; pointer-events:none; z-index:1000; }
        .confetti { position:absolute; width:10px; height:10px; animation: confetti-fall 3s linear forwards; }
        @keyframes confetti-fall { 0% { transform: translateY(-20vh) rotate(0deg); opacity:1 } 100% { transform: translateY(120vh) rotate(360deg); opacity:0 } }

        .thank-you-message { position: fixed; top:50%; left:50%; transform: translate(-50%, -50%) scale(0); background: linear-gradient(45deg,#FFD700,#FFA500); color:#8B4513; padding:20px 28px; border-radius:14px; font-weight:bold; z-index:1001; transition:all 0.35s ease; }
        .thank-you-message.show { transform: translate(-50%, -50%) scale(1); }

        .funny-message { position: fixed; top:18%; left:50%; transform: translate(-50%, -50%) scale(0); background: linear-gradient(45deg,#FF69B4,#FF1493); color:#fff; padding:14px 20px; border-radius:12px; z-index:1002; transition: all 0.25s ease; }
        .funny-message.show { transform: translate(-50%, -50%) scale(1); }

        .hearts { position:absolute; width:100%; height:100%; pointer-events:none; top:0; left:0; }
        .heart { position:absolute; font-size:20px; animation: float-heart 2.5s ease-in forwards; }
        @keyframes float-heart { 0% { transform: translateY(0) scale(0.5); opacity:0 } 30% { opacity:1 } 100% { transform: translateY(-120px) scale(1); opacity:0 } }
    </style>
</head>
<body>
    <div class="container">
        <div class="click-instruction">Click to open your special message sir! 💌</div>
        <div class="envelope" id="envelope" role="button" aria-label="Open envelope">
            <div class="envelope-back">
                <div class="message-card">
                    <div class="message-header"><h2>Dear Sir Randy</h2></div>
                    <div class="message-content">
                        <p>Hi Sir! Thanks for being such a cool and kind teacher. You always make class feel lighter, even when our brains are clearly out of service! 😂</p>
                    </div>
                    <div class="question-section">
                        <div class="question">Sir, mabuot po ba ako na estudyante? 🤔</div>
                        <div class="answer-buttons">
                            <button class="btn btn-yes" id="yesBtn">Yes! 😊</button>
                            <button class="btn btn-no" id="noBtn">No 😔</button>
                        </div>
                    </div>
                </div>
            </div>
            <div class="envelope-front"></div>
            <div class="envelope-seal">💌</div>
            <div class="hearts" id="heartsContainer"></div>
        </div>
    </div>

    <div class="celebration" id="celebration"></div>
    <div class="thank-you-message" id="thankYouMessage">🎉 Salamat Sir — sabi ko: mabuot talaga ako! 🎉</div>
    <div class="funny-message" id="funnyMessage"><span id="funnyMessageText"></span></div>

    <script>
        // Basic interactivity corrected
        const envelope = document.getElementById('envelope');
        const yesBtn = document.getElementById('yesBtn');
        const noBtn = document.getElementById('noBtn');
        const celebration = document.getElementById('celebration');
        const thankYouMessage = document.getElementById('thankYouMessage');
        const funnyMessage = document.getElementById('funnyMessage');
        const funnyMessageText = document.getElementById('funnyMessageText');
        const heartsContainer = document.getElementById('heartsContainer');

        let isEnvelopeOpen = false;
        let yesButtonScale = 1;
        let noClickCount = 0;

        const funnyMessages = [
            "weh?",
            "ngi grabi man sir😄",
            "ga joke kalng sir",
            "hala si sir! 😏",
            "mali ina na button sir! 😉",
            "seryoso gid ina sir?",
            "ta si sir man",
            "i yes na ina sir",
            "arayyy ko namn sir",
            "ka dako na gad sir san yes button oh"
        ];

        envelope.addEventListener('click', () => {
            if (!isEnvelopeOpen) {
                envelope.classList.add('open');
                isEnvelopeOpen = true;
                const instruction = document.querySelector('.click-instruction');
                if (instruction) instruction.style.display = 'none';
                createHearts(8);
            }
        });

        yesBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            celebrate();
            showThankYouMessage();
        });

        noBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            noClickCount++;
            const idx = Math.min(noClickCount - 1, funnyMessages.length - 1);
            showFunnyMessage(funnyMessages[idx]);

            if (noClickCount <= 10) {
                yesButtonScale += 0.18;
                yesBtn.style.transform = `scale(${yesButtonScale})`;
                yesBtn.style.zIndex = '10';
                yesBtn.style.animation = 'wiggle 0.25s ease-in-out';
                setTimeout(() => { yesBtn.style.animation = ''; }, 350);

                if (noClickCount === 10) {
                    noBtn.style.opacity = '0.35';
                    noBtn.style.cursor = 'not-allowed';
                    noBtn.disabled = true;
                }
            }
        });

        function celebrate() {
            // create confetti pieces
            for (let i = 0; i < 40; i++) {
                const c = document.createElement('div');
                c.className = 'confetti';
                c.style.left = Math.random() * 100 + '%';
                c.style.backgroundColor = ['#FFD700', '#FF69B4', '#00CED1', '#98FB98', '#DDA0DD'][Math.floor(Math.random()*5)];
                c.style.top = (-10 - Math.random()*10) + 'vh';
                c.style.width = (6 + Math.random()*10) + 'px';
                c.style.height = c.style.width;
                c.style.opacity = 1;
                c.style.animationDelay = (Math.random()*0.5) + 's';
                celebration.appendChild(c);
                setTimeout(() => c.remove(), 3500);
            }
        }

        function showThankYouMessage() {
            thankYouMessage.classList.add('show');
            setTimeout(() => thankYouMessage.classList.remove('show'), 2800);
        }

        function showFunnyMessage(text) {
            funnyMessageText.textContent = text;
            funnyMessage.classList.add('show');
            setTimeout(() => funnyMessage.classList.remove('show'), 2000);
        }

        function createHearts(count = 6) {
            for (let i = 0; i < count; i++) {
                const h = document.createElement('div');
                h.className = 'heart';
                h.textContent = '💖';
                // position randomly within envelope
                const x = 20 + Math.random() * 60; // percent
                const y = 40 + Math.random() * 40; // percent
                h.style.left = x + '%';
                h.style.top = y + '%';
                h.style.opacity = 0;
                heartsContainer.appendChild(h);
                // staggered animation and removal
                setTimeout(() => { h.style.opacity = 1; h.style.transform = 'translateY(-100px)'; }, 50 + i * 150);
                setTimeout(() => { h.remove(); }, 3000 + i * 200);
            }
        }
    </script>
</body>
</html>
            transition: all 0.3s ease;
            border: 3px solid #FFB6C1;
        }

        .funny-message.show {
            opacity: 1;
            transform: translate(-50%, -50%) scale(1) rotate(0deg);
        }

        .funny-message::before {
            content: '💭';
            position: absolute;
            top: -15px;
            left: -15px;
            font-size: 30px;
            animation: bounce 1s ease-in-out infinite;
        }



        .click-instruction {
            position: absolute;
            top: -40px;
            left: 50%;
            transform: translateX(-50%);
            color: white;
            font-size: 16px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
            animation: pulse 2s infinite;
        }

        @keyframes pulse {
            0%, 100% { opacity: 0.7; }
            50% { opacity: 1; }
        }

        .hearts {
            position: absolute;
            width: 100%;
            height: 100%;
            pointer-events: none;
        }

        .heart {
            position: absolute;
            color: #FF69B4;
            font-size: 20px;
            animation: float-heart 3s ease-in-out infinite;
        }

        @keyframes float-heart {
            0% {
                transform: translateY(0) rotate(0deg);
                opacity: 0;
            }
            50% {
                opacity: 1;
            }
            100% {
                transform: translateY(-100px) rotate(360deg);
                opacity: 0;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="click-instruction">Click to open your special message sir! 💌</div>
        <div class="envelope" id="envelope">
            <div class="envelope-back">
                <div class="envelope-corner-decoration"></div>
                <div class="envelope-corner-decoration"></div>
                <div class="envelope-corner-decoration"></div>
                <div class="envelope-corner-decoration"></div>
                <div class="envelope-address-lines">
                    <div class="address-line"></div>
                    <div class="address-line"></div>
                    <div class="address-line"></div>
                </div>
                <div class="envelope-decoration">Happy Teachers' Day po sir randy</div>
                <div class="message-card">
                    <div class="message-header">
                        <h2>Dear sir randy </h2>
                    </div>
                    <div class="message-content">
                        <p>Hi Sir!!! Thanks for being such a cool and kind teacher You always make class feel lighter, even when our brains are clearly out of service! 😂</p>
                    </div>
                    <div class="question-section">
                        <div class="question">sir mabuot po ba ako na estudyante? 🤔</div>
                        <div class="answer-buttons">
                            <button class="btn btn-yes" id="yesBtn">Yes! 😊</button>
                            <button class="btn btn-no" id="noBtn">No 😔</button>
                        </div>
                    </div>
                </div>
            </div>
            <div class="envelope-front"></div>
            <div class="envelope-seal">💌</div>
        </div>
    </div>



    <div class="celebration" id="celebration"></div>
    <div class="thank-you-message" id="thankYouMessage">
        🎉 salamat sir sabi kona mabuot talaga ako🎉
        <div

    <div class="funny-message" id="funnyMessage">
        <div id="funnyMessageText"></div>
    </div>

    <script>
        let isEnvelopeOpen = false;
        let yesButtonScale = 1;
        let isPlaying = false;

        // Envelope opening functionality
        document.getElementById('envelope').addEventListener('click', function() {
            if (!isEnvelopeOpen) {
                this.classList.add('open');
                isEnvelopeOpen = true;
                document.querySelector('.click-instruction').style.display = 'none';
                createHearts();
            }
        });

        // Yes button functionality
        document.getElementById('yesBtn').addEventListener('click', function(e) {
            e.stopPropagation();
            celebrate();
            showThankYouMessage();
        });

        // Funny messages for each click
        const funnyMessages = [
            "weh?",
            "ngi grabi man sir😄",
            "ga joke kalng sir",
            "hala si sir! 😏",
            "mali ina na button sir! 😉",
            "seryuso gad ina sir?",
            "ta si sir man",
            "i yes na ina sir",
            "arayyy ko namn sir",
            "ka dako na gad sir san yes button oh"
        ];

        // No button functionality - makes Yes button bigger (10 clicks max)
        let noClickCount = 0;
        document.getElementById('noBtn').addEventListener('click', function(e) {
            e.stopPropagation();
            noClickCount++;
            
            if (noClickCount <= 10) {
                // Show funny message
                showFunnyMessage(funnyMessages[noClickCount - 1]);
                
                yesButtonScale += 0.2;
                const yesBtn = document.getElementById('yesBtn');
                yesBtn.style.transform = scale(${yesButtonScale});
                yesBtn.style.zIndex = '10';
                
                // Add wiggle and glow animations
                yesBtn.style.animation = 'wiggle 0.2s ease-in-out, bounce 0.3s ease-out';
                setTimeout(() => {
                    yesBtn.style.animation = 'pulse-glow 0.8s ease-in-out infinite';
                }, 300);
                
                // After 10 clicks, disable the No button and make it fade
                if (noClickCount === 10) {
                    this.style.opacity = '0.3';
                    this.style.cursor = 'not-allowed';
                    this.disabled = true;
                }
            }
        });

        // Add shake animation
        const style = document.createElement('style');
        style.textContent = `
            @keyframes shake {
                0%, 100% { transform: scale(${yesButtonScale}) translateX(0); }
                25% { transform: scale(${yesButtonScale}) translateX(-5px); }
                75% { transform: scale(${yesButtonScale}) translateX(5px); }
            }
        `;
        document.head.appendChild(style);

        // Celebration function
        function celebrate() {
            const celebration = document.getElementById('celebration');
            
            // Create confetti
            for (let i = 0; i < 50; i++) {
                setTimeout(() => {
                    const confetti = document.createElement('div');
                    confetti.className = 'confetti';
                    confetti.style.left = Math.random() * 100 + '%';
                    confetti.style.backgroundColor = ['#FFD700', '#FF69B4', '#00CED1', '#98FB98', '#DDA0DD'][Math.floor(Math.random() * 5)];
                    confetti.style.animationDelay = Math.random() * 2 + 's';
                    celebration.appendChild(confetti);
                    
                    setTimeout(() => {
                        confetti.remove();
                    }, 3000);
                }, i * 50);
            }
        }

        // Show thank you message
        function showThankYouMessage() {
            const message = document.getElementById('thankYouMessage');
            message.classList.add('show');
            
            setTimeout(() => {
                message.classList.remove('show');
            }, 3000);
        }

        // Show funny message
        function showFunnyMessage(text) {
            const message = document.getElementById('funnyMessage');
            const messageText = document.getElementById('funnyMessageText');
            messageText.textContent = text;
            message.classList.add('show');
            
            setTimeout(() => {
                message.classList.remove('show');
            }, 3000);
        }

        // Create floating hearts
        function createHear