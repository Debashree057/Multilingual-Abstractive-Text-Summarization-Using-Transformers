const API_URL = 'http://localhost:8000';

const inputTextarea = document.getElementById('input-text');
const outputTextarea = document.getElementById('output-text');
const maxLengthInput = document.getElementById('max-length');
const minLengthInput = document.getElementById('min-length');
const summarizeBtn = document.getElementById('summarize-btn');
const languageSelect = document.getElementById('language');
const loadingDiv = document.getElementById('loading');
const errorDiv = document.getElementById('error');

summarizeBtn.addEventListener('click', handleSummarize);
inputTextarea.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        handleSummarize();
    }
});


async function handleSummarize() {
    const text = inputTextarea.value.trim();
    
    if (!text) {
        showError('Please enter some text to summarize.');
        return;
    }

    const language = languageSelect.value;

    if (!language) {
        showError('Please select a language.');
        return;
    }

    clearError();
    outputTextarea.value = '';
    
    setLoading(true);

    try {
        const summary = await summarizeText(text, language);
        outputTextarea.value = summary;
        clearError();
    } catch (error) {
        showError(`Error: ${error.message}`);
        outputTextarea.value = '';
    } finally {
        setLoading(false);
    }
}

/**
 * Send request to the summarization API
 * @param {string} text 
 * @param {string} language 
 * @returns {Promise<string>} 
 */
async function summarizeText(text, language) {
    try {
        const response = await fetch(`${API_URL}/summarize`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                text: text,
                language: language
            })
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Failed to summarize text');
        }

        const data = await response.json();
        return data.summary;
    } catch (error) {
        if (error.message.includes('fetch')) {
            throw new Error('Could not connect to the server. Make sure the backend is running on http://localhost:8000');
        }
        throw error;
    }
}

/**
 * Show error message
 * @param {string} message 
 */
function showError(message) {
    errorDiv.textContent = message;
    errorDiv.style.display = 'block';
}

/**
 * Clear error message
 */
function clearError() {
    errorDiv.style.display = 'none';
    errorDiv.textContent = '';
}

/**
 * Set loading state
 * @param {boolean} isLoading 
 */
function setLoading(isLoading) {
    if (isLoading) {
        loadingDiv.style.display = 'block';
        summarizeBtn.disabled = true;
        summarizeBtn.textContent = 'Summarizing...';
    } else {
        loadingDiv.style.display = 'none';
        summarizeBtn.disabled = false;
        summarizeBtn.textContent = 'Summarize Text';
    }
}

window.addEventListener('load', async () => {
    try {
        const response = await fetch(`${API_URL}/`);
        if (response.ok) {
            console.log('✓ Backend API is running');
        }
    } catch (error) {
        console.warn('⚠ Backend API is not running. Make sure to start it on http://localhost:8000');
    }
});

