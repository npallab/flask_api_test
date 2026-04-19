// Helper function to create a pause
const delay = (ms) => new Promise(resolve => setTimeout(resolve, ms));

document.getElementById('predictionForm').addEventListener('submit', async function(e) {
    e.preventDefault();

    const formData = {
        user_name: document.getElementById('user_name').value,
        feature1: document.getElementById('feature1').value,
        feature2: document.getElementById('feature2').value
    };

    try {
        const response = await fetch('/api', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        // 1. Prepare the container
        const resultSection = document.getElementById('resultSection');
        const predictionText = document.getElementById('predictionText');
        
        resultSection.style.display = 'block';
        predictionText.innerHTML = ""; // Clear previous results

        // 2. Define what you want to loop over
        // Example: Looping over the keys and values of the response
        const itemsToDisplay = [
            `User: ${data.user}`,
            `Status: ${data.status}`,
            `Prediction: ${data.result}`
        ];

        // 3. The Loop with 1 second delay
        for (const item of itemsToDisplay) {
            const p = document.createElement('p');
            p.innerText = item;
            p.style.opacity = "0";
            p.style.transition = "opacity 0.5s";
            
            predictionText.appendChild(p);
            
            // Trigger fade in
            setTimeout(() => { p.style.opacity = "1"; }, 10);
            
            // Wait 1 second before showing the next item
            await delay(1000); 
        }

    } catch (error) {
        console.error('Error:', error);
        alert("Something went wrong!");
    }
});