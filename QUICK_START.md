# 🚀 Quick Start Guide for Team Members

This guide is for team members who just want to use the Transcript Converter tool.

## Using the Web App (Easiest!)

### Step 1: Access the App
Visit: `[URL will be provided after deployment]`

### Step 2: Upload Your File
1. Click "Browse files" or drag and drop your transcript file
2. Supported formats: `.vtt` or `.docx`

### Step 3: Process
1. Click the blue "Process File" button
2. Wait a few seconds while the app processes your transcript

### Step 4: Download
1. Review the preview table to ensure everything looks correct
2. Click "Download CSV File"
3. Save the file to your computer

**That's it!** Your transcript is now converted to CSV format with keywords extracted.

## What You'll Get

Your CSV file will have these columns:

| Column | What It Contains |
|--------|------------------|
| **Speaker** | Who said it (e.g., "John Smith") |
| **Timestamp** | When they said it (e.g., "00:01:23") |
| **Text** | What they said |
| **Keywords** | Important terms extracted (tools, companies, topics) |

## File Format Tips

### For VTT Files
Your file should look like this:
```
WEBVTT

00:00:01.000 --> 00:00:05.000
<v John Smith>Hello everyone, welcome to the meeting.
```

### For DOCX Files
Your file should have lines like:
```
John Smith [00:01:23]: Hello everyone, welcome to the meeting.
```

Or simply:
```
John Smith: Hello everyone, welcome to the meeting.
```

## Common Questions

### Q: What if my file doesn't have timestamps?
**A:** That's okay! The tool will still extract speakers and text. The timestamp column will just be empty.

### Q: Can I upload multiple files at once?
**A:** Currently, you need to process files one at a time. Just upload, process, download, then repeat for the next file.

### Q: What if the speaker names aren't detected correctly?
**A:** Make sure your transcript follows one of the supported formats (see above). If issues persist, contact the person who set up the tool.

### Q: How long does processing take?
**A:** Usually just a few seconds, even for long transcripts.

### Q: Is my data secure?
**A:** Files are processed in memory and not stored on any server. Once you close the browser, everything is deleted.

### Q: Can I edit the CSV after downloading?
**A:** Yes! Open it in Excel, Google Sheets, or any spreadsheet program.

## Need Help?

If you encounter any issues:
1. Try refreshing the page
2. Check that your file is in the correct format
3. Contact [your IT contact or tool administrator]

## Tips for Best Results

✅ **DO:**
- Use clear speaker labels in your transcripts
- Include timestamps if available
- Check the preview before downloading

❌ **DON'T:**
- Upload files larger than 200MB (though most transcripts are much smaller)
- Use special characters in speaker names if possible
- Forget to download your CSV before closing the browser

---

Happy converting! 🎉