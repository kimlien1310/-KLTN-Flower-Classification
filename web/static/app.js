const form = document.querySelector('#upload-form');
const fileInput = document.querySelector('#image');
let previewUrl;
document.querySelector('#preview-image').addEventListener('error', () => {
  document.querySelector('#preview').hidden = true;
});
const setText = (selector, value) => { document.querySelector(selector).textContent = value; };

fileInput.addEventListener('change', () => {
  if (previewUrl) URL.revokeObjectURL(previewUrl);
  const file = fileInput.files[0];
  document.querySelector('#preview').hidden = !file;
  document.querySelector('#prediction').hidden = true;
  document.querySelector('#empty').hidden = false;
  document.querySelector('#error').hidden = true;
  if (file) {
    previewUrl = URL.createObjectURL(file);
    document.querySelector('#preview-image').src = previewUrl;
    setText('#filename', file.name);
  }
});

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const file = fileInput.files[0];
  const error = document.querySelector('#error');
  error.hidden = true;
  document.querySelector('#prediction').hidden = true;
  if (!file || file.size > 10 * 1024 * 1024) {
    error.textContent = 'Hãy chọn một ảnh không quá 10 MiB.';
    error.hidden = false;
    return;
  }
  const button = document.querySelector('#submit');
  button.disabled = true;
  fileInput.disabled = true;
  document.querySelector('#results').setAttribute('aria-busy', 'true');
  setText('#status', 'Đang nhận diện ảnh…');
  const start = performance.now();
  try {
    const data = new FormData();
    data.append('image', file);
    const response = await fetch('/predict', { method: 'POST', body: data });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || 'Chưa xử lý được yêu cầu.');
    document.querySelector('#empty').hidden = true;
    document.querySelector('#prediction').hidden = false;
    setText('#flower-name', result.top1.display_name);
    setText('#scientific-name', result.top1.scientific_name || 'Tên khoa học chưa xác định');
    setText('#vietnamese-name', result.top1.vietnamese_name || 'Tên tiếng Việt chưa xác minh');
    const warning = document.querySelector('#warning');
    warning.textContent = result.message;
    warning.hidden = !result.warning;
    const list = document.querySelector('#top-five');
    list.replaceChildren();
    result.top5.forEach((flower) => {
      const row = document.createElement('li');
      const candidate = document.createElement('div');
      candidate.className = 'candidate';
      const label = document.createElement('span');
      label.textContent = flower.display_name;
      const score = document.createElement('strong');
      const percent = flower.score * 100;
      score.textContent = percent > 0 && percent < 0.01 ? '< 0,01%' :
        `${percent.toLocaleString('vi-VN', { maximumFractionDigits: 2 })}%`;
      candidate.append(label, score);
      const track = document.createElement('div');
      track.className = 'score-track';
      const fill = document.createElement('div');
      fill.className = 'score-fill';
      fill.style.width = `${flower.score * 100}%`;
      track.append(fill);
      const science = document.createElement('small');
      science.textContent = flower.scientific_name || 'Tên khoa học chưa xác định';
      row.append(candidate, science, track);
      list.append(row);
    });
    setText('#response-time', `Phản hồi trình duyệt: ${Math.round(performance.now() - start)} ms`);
  } catch (problem) {
    error.textContent = problem.message;
    error.hidden = false;
  } finally {
    button.disabled = false;
    fileInput.disabled = false;
    document.querySelector('#results').setAttribute('aria-busy', 'false');
    setText('#status', '');
  }
});
