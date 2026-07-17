const fileInput = document.getElementById('fileInput');
const uploadArea = document.getElementById('uploadArea');
const uploadText = document.getElementById('uploadText');
const imagePreview = document.getElementById('imagePreview');
const analyzeBtn = document.getElementById('analyzeBtn');

// Cek apakah elemen tersedia (hanya aktif di halaman /diagnosis)
if (fileInput && analyzeBtn) {
    let selectedFile = null;

    // Visualisasi Drag & Drop
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.classList.add('bg-emerald-50', 'border-emerald-400');
    });
    uploadArea.addEventListener('dragleave', () => uploadArea.classList.remove('bg-emerald-50', 'border-emerald-400'));
    uploadArea.addEventListener('drop', () => uploadArea.classList.remove('bg-emerald-50', 'border-emerald-400'));

    // Preview Gambar
    fileInput.addEventListener('change', function(event) {
        const file = event.target.files[0];
        if (file) {
            selectedFile = file;
            const reader = new FileReader();
            reader.onload = function(e) {
                imagePreview.src = e.target.result;
                imagePreview.classList.remove('hidden');
                uploadText.classList.add('hidden');
                uploadArea.classList.replace('p-8', 'p-1');
                analyzeBtn.disabled = false;
                
                document.getElementById('resultArea').classList.add('hidden');
                document.getElementById('emptyState').classList.remove('hidden');
                document.getElementById('errorMessage').classList.add('hidden');
            }
            reader.readAsDataURL(file);
        }
    });

    // Hit ke API
    analyzeBtn.addEventListener('click', async function() {
        if (!selectedFile) return;

        analyzeBtn.disabled = true;
        document.getElementById('btnText').textContent = "Memproses...";
        document.getElementById('btnSpinner').classList.remove('hidden');
        
        document.getElementById('errorMessage').classList.add('hidden');
        document.getElementById('emptyState').classList.add('hidden');
        document.getElementById('resultArea').classList.add('hidden');
        document.getElementById('diseaseInfoBlock').classList.add('hidden');

        const formData = new FormData();
        formData.append('file', selectedFile);

        try {
            const response = await fetch('/api/v1/predict', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (response.ok) {
                document.getElementById('resultLabel').textContent = data.prediction.replace(/_/g, ' ');
                const percent = (data.confidence * 100).toFixed(1);
                document.getElementById('confidenceValue').textContent = percent + '%';
                
                setTimeout(() => { document.getElementById('confidenceBar').style.width = percent + '%'; }, 100);

                if (data.info) {
                    document.getElementById('symptomsText').textContent = data.info.symptoms;
                    document.getElementById('recommendationsText').textContent = data.info.recommendations;
                    
                    const diseaseList = document.getElementById('diseaseList');
                    diseaseList.innerHTML = '';
                    if (data.info.possible_diseases.length > 0) {
                        data.info.possible_diseases.forEach(disease => {
                            const li = document.createElement('li');
                            li.textContent = disease;
                            diseaseList.appendChild(li);
                        });
                    } else {
                        const li = document.createElement('li');
                        li.textContent = "Kondisi Sehat. Tidak ditemukan masalah.";
                        li.className = "text-emerald-700 font-bold list-none ml-0";
                        diseaseList.appendChild(li);
                    }
                    document.getElementById('diseaseInfoBlock').classList.remove('hidden');
                }
                document.getElementById('resultArea').classList.remove('hidden');
            } else {
                throw new Error(data.detail || "Server Error.");
            }
        } catch (error) {
            const errElem = document.getElementById('errorMessage');
            errElem.textContent = "Gagal memproses: " + error.message;
            errElem.classList.remove('hidden');
            document.getElementById('emptyState').classList.remove('hidden');
        } finally {
            document.getElementById('btnText').textContent = "Jalankan Analisis";
            document.getElementById('btnSpinner').classList.add('hidden');
            analyzeBtn.disabled = false;
        }
    });
}