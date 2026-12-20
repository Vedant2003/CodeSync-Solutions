
chrome.runtime.onInstalled.addListener(() => {
    console.log("CodeSync extension installed successfully!");
});

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {

    if (message.type !== "SUBMIT_ACCEPTED") {
        return;
    }

    fetch("http://127.0.0.1:8000/submissions", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(message.submission)
    })
        .then(async response => {
            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.detail || "Backend request failed"
                );
            }

            sendResponse({
                success: true,
                github_file_url: data.github_file_url,
                commit_url: data.commit_url
            });
        })
        .catch(error => {
            console.error("CodeSync background error:", error);

            sendResponse({
                success: false,
                error: error.message
            });
        });

    return true;
});
