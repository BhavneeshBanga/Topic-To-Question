let currentAnswer = null;

async function generate(){
    const topic = document.getElementById("topic").value || "General Knowledge";
    const difficulty = document.getElementById("difficulty").value;

    // Clear previous results
    document.getElementById("result").innerHTML = "";
    document.getElementById("options").innerHTML = "";

    // Show loading state
    const idleState = document.getElementById("idle-state");
    const questionSection = document.getElementById("question-section");

    idleState.style.display = "none";
    questionSection.style.display = "flex";

    const qBox = document.getElementById("question-box");
    qBox.className = "loading";
    qBox.innerText = "Generating";

    const res = await fetch("/generate",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({topic, difficulty})
    });

    const data = await res.json();

    qBox.className = "";
    qBox.innerText = data.question;

    let optionsHTML = "";
    for(let key in data.options){
        optionsHTML += `<button class="option-btn" onclick="answer('${key}')">
            <strong>${key}</strong>${data.options[key]}
        </button>`;
    }

    document.getElementById("options").innerHTML = optionsHTML;
    currentAnswer = data.correct_answer;
}

async function answer(choice){
    const res = await fetch("/check",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({answer: choice})
    });

    const data = await res.json();

    const isCorrect = data.correct;
    const statusColor = isCorrect ? "#4ade80" : "#f87171";
    const statusText  = isCorrect ? "Correct ✓" : "Incorrect ✗";
    const statusBg    = isCorrect ? "rgba(74,222,128,0.08)" : "rgba(248,113,113,0.08)";
    const statusBorder= isCorrect ? "rgba(74,222,128,0.2)"  : "rgba(248,113,113,0.2)";

    document.getElementById("result").innerHTML = `
        <div style="background:${statusBg}; border:1px solid ${statusBorder}; border-radius:10px; padding:18px 20px;">
            <h3 style="color:${statusColor}; margin-bottom:6px;">${statusText}</h3>
            <div class="result-divider"></div>
            <p><strong>Answer:</strong> ${data.correct_answer}</p>
            <p style="color:#64748b; font-size:0.8rem; margin-top:6px;">${data.explanation}</p>
        </div>
    `;

    // Disable all option buttons after answering
    document.querySelectorAll(".option-btn").forEach(btn => {
        btn.style.pointerEvents = "none";
        btn.style.opacity = "0.5";
    });
}