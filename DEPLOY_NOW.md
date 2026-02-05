# 🚀 Deploy Your Transcript Converter in 10 Minutes

Follow these exact steps to get your app online and share it with your team.

## Step 1: Create a GitHub Account (if you don't have one)

1. Go to [github.com](https://github.com)
2. Click "Sign up"
3. Follow the prompts to create your account
4. Verify your email

## Step 2: Install GitHub Desktop (Easiest Way)

1. Go to [desktop.github.com](https://desktop.github.com)
2. Download and install GitHub Desktop for Mac
3. Open GitHub Desktop
4. Sign in with your GitHub account

## Step 3: Create a Repository

### In GitHub Desktop:

1. Click **"File"** → **"New Repository"**
2. Fill in:
   - **Name**: `transcript-converter`
   - **Local Path**: Click "Choose..." and select `/Users/rachelmiles/Desktop`
   - **Initialize with README**: Leave UNCHECKED (we already have files)
3. Click **"Create Repository"**

### Add Your Files:

1. GitHub Desktop will show all your files in the "Changes" tab
2. In the bottom left, add a commit message: `Initial commit`
3. Click **"Commit to main"**
4. Click **"Publish repository"** at the top
5. Make sure **"Keep this code private"** is UNCHECKED (Streamlit needs public repos for free hosting)
6. Click **"Publish Repository"**

✅ Your code is now on GitHub!

## Step 4: Deploy to Streamlit Cloud

### Sign Up:

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **"Continue with GitHub"**
3. Sign in with your GitHub account
4. Click **"Authorize streamlit"** when prompted

### Deploy Your App:

1. Click the **"New app"** button (big blue button)
2. You'll see a form with three fields:

   **Repository:**
   - Select `YOUR_USERNAME/transcript-converter`
   
   **Branch:**
   - Leave as `main`
   
   **Main file path:**
   - Type: `app.py`

3. Click **"Deploy!"** (bottom right)

### Wait for Deployment:

- You'll see a build log with lots of text scrolling
- This takes 2-5 minutes
- When you see "Your app is live!" you're done!

## Step 5: Get Your App URL

Once deployed, you'll see your app URL at the top:
```
https://YOUR_USERNAME-transcript-converter.streamlit.app
```

**Copy this URL and share it with your team!**

## Step 6: Test Your App

1. Click on the URL to open your app
2. Try uploading the sample file: `sample_files/sample.vtt`
3. Click "Process File"
4. Download the CSV to verify it works

## Troubleshooting

### "Build failed" Error

**Most common cause:** Missing dependencies

**Fix:**
1. In GitHub Desktop, open the repository folder
2. Check that `requirements.txt` exists and has content
3. If you made changes, commit and push again:
   - Make your changes
   - In GitHub Desktop: Commit → Push origin

### "App not loading" Error

**Fix:**
1. Go to your Streamlit Cloud dashboard
2. Click on your app
3. Click the "⋮" menu (three dots)
4. Select "Reboot app"
5. Wait 1-2 minutes

### Can't find my repository

**Fix:**
1. Make sure you published the repository (Step 3)
2. Check that the repository is public (not private)
3. Refresh the Streamlit Cloud page

## Updating Your App Later

If you need to make changes:

1. Edit files on your computer
2. In GitHub Desktop:
   - You'll see changed files
   - Add a commit message (e.g., "Fixed bug")
   - Click "Commit to main"
   - Click "Push origin"
3. Streamlit will automatically update your app in 1-2 minutes

## Alternative: If You Don't Want to Use GitHub

You can run the app locally and share it on your network:

1. Open Terminal
2. Navigate to the folder:
   ```bash
   cd /Users/rachelmiles/Desktop/transcript-converter
   ```
3. Create virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the app:
   ```bash
   streamlit run app.py
   ```
6. Share the URL shown in Terminal with your team (only works on same network)

## Need More Help?

- **Detailed guide**: Open `DEPLOYMENT.md` in your project folder
- **Streamlit docs**: [docs.streamlit.io](https://docs.streamlit.io)
- **Video tutorial**: Search YouTube for "deploy streamlit app"

---

🎉 That's it! Your app should now be live and accessible to your team!