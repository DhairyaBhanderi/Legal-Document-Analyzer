# UI Screenshots Required

To complete the README documentation, capture the following screenshots:

## Required Screenshots

### 1. demo-main.png (800px width)
- **View**: Landing page / Initial state
- **Capture**: Full interface showing both input mode buttons
- **Focus**: Clean header, radio buttons, empty state

### 2. ui-upload.png (750px width)
- **View**: File upload mode with a file selected
- **Capture**: File uploader + file metadata metrics (Name, Size, Type)
- **Focus**: File preview cards showing document stats

### 3. ui-results.png (750px width)
- **View**: Analysis results after processing
- **Capture**: Tabbed output showing "Benefits & Rights" tab active
- **Focus**: Formatted markdown content with categorized points
- **Include**: Processing time metrics above results

### 4. ui-text.png (750px width)
- **View**: Text paste mode with sample text
- **Capture**: Text area filled with ~500 characters
- **Focus**: Character/word counters, usage percentage metrics

### 5. ui-sidebar.png (300px width)
- **View**: Sidebar panel
- **Capture**: Full sidebar including About, Technology, and Performance sections
- **Focus**: Metrics display (Avg Time, Max Size)

## Screenshot Instructions

1. **Start the application:**
   ```bash
   python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
   python -m streamlit run streamlit_app.py --server.port 8501
   ```

2. **Browser setup:**
   - Use Chrome/Edge
   - Window width: 1400px for main shots, 400px for sidebar
   - Zoom: 100%
   - Clean state: No browser extensions visible

3. **Capture tool:**
   - Windows: Win + Shift + S (Snipping Tool)
   - Crop to content only (no browser chrome)
   - Save as PNG in this `assets/` directory

4. **File naming:**
   - Use exact names listed above
   - Lowercase only
   - PNG format only

## Sample Text for ui-text.png

Use this sample for demonstration:
```
By using this service, you agree to the following terms. You are granted a non-exclusive, revocable license to access our platform. We reserve the right to modify or terminate service at any time without notice. Your data will be stored on our servers and may be shared with third-party analytics providers. You are responsible for maintaining the confidentiality of your account credentials. We are not liable for any damages arising from service interruptions or data loss.
```

## Verification

After capturing, verify:
- [ ] All 5 images exist in `assets/` directory
- [ ] File sizes are reasonable (50-500KB each)
- [ ] Images are clear and properly cropped
- [ ] Dimensions match specifications
- [ ] No personal/sensitive information visible
