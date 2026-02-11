import base64

# 1. 이미지를 그대로 base64 (리사이즈 없이 - PIL 없으므로)
with open(r'e:\4_files 4\17_water\back.png', 'rb') as f:
    b64 = base64.b64encode(f.read()).decode('ascii')
print(f"Base64 size: {len(b64)} chars")

# 2. HTML 파일 읽기
with open(r'e:\4_files 4\17_water\water.html', 'r', encoding='utf-8', errors='replace') as f:
    html = f.read()

# 3. 기존 src 교체
old_marker = "bgImage.src='"
idx_start = html.find(old_marker)
if idx_start == -1:
    print("ERROR: marker not found")
    exit(1)
idx_start += len(old_marker)
idx_end = html.find("';", idx_start)
data_uri = f"data:image/png;base64,{b64}"
html = html[:idx_start] + data_uri + html[idx_end:]
print(f"Replaced src, total HTML size: {len(html)} chars")

# 4. 저장 (UTF-8)
with open(r'e:\4_files 4\17_water\water.html', 'w', encoding='utf-8', newline='\n') as f:
    f.write(html)
print("Done!")
