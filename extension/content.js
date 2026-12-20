
console.log("CodeSync extension loaded!");

async function processSubmission() {
    const currentUrl = window.location.href;

    // Only process LeetCode submission-detail pages.
    const submissionMatch = currentUrl.match(
        /\/problems\/([^/]+)\/submissions\/(\d+)/
    );

    if (!submissionMatch) {
        return;
    }

    const problemSlug = submissionMatch[1];
    const submissionId = submissionMatch[2];

    // Check the actual submission verdict.
    const pageText = document.body.innerText;

    const isAccepted =
        /\bAccepted\b/.test(pageText) &&
        /\d+\s*\/\s*\d+\s*testcases passed/i.test(pageText);

    if (!isAccepted) {
        console.log("CodeSync: Submission is not Accepted.");
        return;
    }

    // Extract the submitted source code.
    const codeElement = document.querySelector(
        "pre code[class*='language-']"
    );

    if (!codeElement) {
        console.log("CodeSync: Submitted code not found.");
        return;
    }

    const languageClass = [...codeElement.classList].find(
        className => className.startsWith("language-")
    );

    const language = languageClass?.replace("language-", "");

    const languageMap = {
        cpp: "cpp",
        python: "python",
        java: "java"
    };

    if (!languageMap[language]) {
        console.log("CodeSync: Unsupported language:", language);
        return;
    }

    const code = codeElement.textContent
        .split("\n")
        .map(line => line.replace(/^\s*\d+/, ""))
        .join("\n");

    const problemName = problemSlug
        .split("-")
        .map(word => word.charAt(0).toUpperCase() + word.slice(1))
        .join(" ");

    const submission = {
        platform: "leetcode",
        problem_name: problemName,
        problem_url: `https://leetcode.com/problems/${problemSlug}/`,
        language: languageMap[language],
        code: code,
        status: "Accepted",
        problem_statement: ""
    };

    // Avoid uploading the same submission twice in this tab.
    const storageKey = `codesync_${submissionId}`;

    if (sessionStorage.getItem(storageKey)) {
        console.log("CodeSync: Submission already processed.");
        return;
    }

    console.log("CodeSync: Sending accepted submission...");

    chrome.runtime.sendMessage(
        {
            type: "SUBMIT_ACCEPTED",
            submission: submission
        },
        response => {
            if (chrome.runtime.lastError) {
                console.error(
                    "CodeSync extension error:",
                    chrome.runtime.lastError.message
                );
                return;
            }

            if (response?.success) {
                sessionStorage.setItem(storageKey, "true");

                console.log(
                    "CodeSync: Successfully uploaded!",
                    response.github_file_url
                );
            } else {
                console.error(
                    "CodeSync upload failed:",
                    response?.error
                );
            }
        }
    );
}

function waitForAcceptedSubmission() {
    let attempts = 0;

    const timer = setInterval(() => {
        attempts++;

        const pageText = document.body.innerText;

        const isAccepted =
            /\bAccepted\b/.test(pageText) &&
            /\d+\s*\/\s*\d+\s*testcases passed/i.test(pageText);

        if (isAccepted) {
            clearInterval(timer);

            console.log("CodeSync: Accepted verdict detected!");

            processSubmission();
        }

        if (attempts >= 30) {
            clearInterval(timer);

            console.log(
                "CodeSync: Accepted verdict not detected after 30 seconds."
            );
        }
    }, 1000);
}

waitForAcceptedSubmission();
