// Initialize when page loads
document.addEventListener('DOMContentLoaded', () => {
    updateStatus();

    // Refresh status every 3 seconds
    setInterval(updateStatus, 3000);
});

// =========================
// STATUS CHECK
// =========================
async function updateStatus() {
    try {
        const response = await fetch('/api/status');
        const data = await response.json();

        const modelStatus = document.getElementById('model-status');
        const dataStatus = document.getElementById('data-status');

        if (data.model_trained) {
            modelStatus.innerHTML = "✅ Model Trained";
            modelStatus.className = "status-badge success";
        } else {
            modelStatus.innerHTML = "⚠️ Model Not Trained";
            modelStatus.className = "status-badge";
        }

        if (data.data_exists) {
            dataStatus.innerHTML = "📊 Data Generated";
            dataStatus.className = "status-badge success";
        } else {
            dataStatus.innerHTML = "❌ Data Not Generated";
            dataStatus.className = "status-badge";
        }

    } catch (error) {
        console.error("Status Error:", error);
    }
}

// =========================
// GENERATE DATA
// =========================
async function generateData() {

    const btn = document.getElementById('generate-btn');
    const message = document.getElementById('generate-message');

    btn.disabled = true;
    btn.innerHTML = "⏳ Generating Data...";

    try {

        const response = await fetch('/api/generate-data', {
            method: 'POST'
        });

        const data = await response.json();

        if (data.success) {
            showMessage(
                message,
                "✅ Iris dataset generated successfully!",
                "success"
            );

            updateStatus();

        } else {
            showMessage(
                message,
                "❌ " + data.error,
                "error"
            );
        }

    } catch (error) {

        showMessage(
            message,
            "❌ " + error.message,
            "error"
        );

    } finally {

        btn.disabled = false;
        btn.innerHTML = "📊 Generate Sample Data";
    }
}

// =========================
// TRAIN MODEL
// =========================
async function trainModel() {

    const btn = document.getElementById('train-btn');
    const message = document.getElementById('train-message');
    const metricsBox = document.getElementById('metrics');

    const modelType =
        document.getElementById('model-type').value;

    const testSize =
        document.getElementById('test-size').value / 100;

    btn.disabled = true;
    btn.innerHTML = "🧠 Training Model...";
    metricsBox.style.display = "none";

    try {

        const response = await fetch('/api/train', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                model_type: modelType,
                test_size: testSize
            })
        });

        const data = await response.json();

        if (data.success) {

            showMessage(
                message,
                "🎉 " + data.message,
                "success"
            );

            // Show Metrics
            document.getElementById('accuracy').innerHTML =
                (data.metrics.accuracy * 100).toFixed(2) + "%";

            document.getElementById('precision').innerHTML =
                (data.metrics.precision * 100).toFixed(2) + "%";

            document.getElementById('recall').innerHTML =
                (data.metrics.recall * 100).toFixed(2) + "%";

            document.getElementById('f1').innerHTML =
                data.metrics.f1_score.toFixed(4);

            metricsBox.style.display = "block";

            metricsBox.scrollIntoView({
                behavior: 'smooth'
            });

            updateStatus();

        } else {

            showMessage(
                message,
                "❌ " + data.error,
                "error"
            );
        }

    } catch (error) {

        showMessage(
            message,
            "❌ " + error.message,
            "error"
        );

    } finally {

        btn.disabled = false;
        btn.innerHTML = "🚀 Train Model";
    }
}

// =========================
// MAKE PREDICTION
// =========================
async function makePrediction() {

    const btn = document.getElementById('predict-btn');
    const message = document.getElementById('predict-message');
    const resultDiv = document.getElementById('prediction-result');

    const sepalLength =
        parseFloat(document.getElementById('sepal-length').value);

    const sepalWidth =
        parseFloat(document.getElementById('sepal-width').value);

    const petalLength =
        parseFloat(document.getElementById('petal-length').value);

    const petalWidth =
        parseFloat(document.getElementById('petal-width').value);

    if (
        isNaN(sepalLength) ||
        isNaN(sepalWidth) ||
        isNaN(petalLength) ||
        isNaN(petalWidth)
    ) {
        showMessage(
            message,
            "⚠️ Please fill all fields correctly.",
            "error"
        );

        return;
    }

    btn.disabled = true;
    btn.innerHTML = "🔮 Predicting...";
    resultDiv.style.display = "none";

    try {

        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                features: [
                    sepalLength,
                    sepalWidth,
                    petalLength,
                    petalWidth
                ]
            })
        });

        const data = await response.json();

        if (data.success) {

            showMessage(
                message,
                "🌸 Prediction Successful!",
                "success"
            );

            document.getElementById(
                'predicted-species'
            ).innerHTML = data.prediction;

            document.getElementById(
                'predicted-confidence'
            ).innerHTML =
                (data.confidence * 100).toFixed(2) + "%";

            resultDiv.style.display = "block";

            resultDiv.scrollIntoView({
                behavior: 'smooth'
            });

        } else {

            showMessage(
                message,
                "❌ " + data.error,
                "error"
            );
        }

    } catch (error) {

        showMessage(
            message,
            "❌ " + error.message,
            "error"
        );

    } finally {

        btn.disabled = false;
        btn.innerHTML = "🌼 Predict Species";
    }
}

// =========================
// MESSAGE FUNCTION
// =========================
function showMessage(element, text, type) {

    element.innerHTML = text;

    element.className = `message ${type}`;

    element.style.display = "block";

    if (type === "success") {
        setTimeout(() => {
            element.style.display = "none";
        }, 4000);
    }

    if (type === "error") {
        setTimeout(() => {
            element.style.display = "none";
        }, 6000);
    }
}