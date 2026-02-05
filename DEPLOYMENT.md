# 🚀 Deployment Guide for Streamlit Cloud

This guide will walk you through deploying your Transcript Converter to Streamlit Cloud for free hosting.

## Prerequisites

- ✅ GitHub account
- ✅ Your transcript-converter code ready
- ✅ All files in the project directory

## Step-by-Step Deployment

### 1. Create a GitHub Repository

#### Option A: Using GitHub Website

1. Go to [github.com](https://github.com)
2. Click the "+" icon in the top right
3. Select "New repository"
4. Name it: `transcript-converter`
5. Choose "Public" (required for free Streamlit hosting)
6. Click "Create repository"

#### Option B: Using Command Line

```bash
# Navigate to your project directory
cd /Users/rachelmiles/Desktop/transcript-converter

# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Transcript Converter app"

# Create repository on GitHub (you'll need to do this via website first)
# Then connect your local repo:
git remote add origin https://github.com/YOUR_USERNAME/transcript-converter.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### 2. Sign Up for Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "Sign up" or "Continue with GitHub"
3. Authorize Streamlit to access your GitHub account
4. Complete the sign-up process

### 3. Deploy Your App

1. **Click "New app"** button in Streamlit Cloud dashboard

2. **Configure your app:**
   - **Repository**: Select `YOUR_USERNAME/transcript-converter`
   - **Branch**: `main`
   - **Main file path**: `app.py`
   - **App URL** (optional): Choose a custom subdomain or use the default

3. **Advanced settings** (optional):
   - Python version: 3.9 or higher
   - Secrets: Not needed for this app

4. **Click "Deploy!"**

5. **Wait for deployment** (usually 2-5 minutes)
   - You'll see a build log showing the installation progress
   - The app will automatically start once deployment is complete

### 4. Share with Your Team

Once deployed, you'll get a URL like:
```
https://YOUR_USERNAME-transcript-converter.streamlit.app
```

Share this URL with your teammates. They can:
- ✅ Access it from any browser
- ✅ Upload and convert transcripts
- ✅ Download CSV files
- ❌ No installation required!

## Updating Your App

### Making Changes

1. Edit your code locally
2. Commit and push to GitHub:

```bash
git add .
git commit -m "Description of changes"
git push
```

3. Streamlit Cloud will automatically detect the changes and redeploy (takes 1-2 minutes)

### Manual Reboot

If needed, you can manually reboot your app:
1. Go to Streamlit Cloud dashboard
2. Click on your app
3. Click the "⋮" menu
4. Select "Reboot app"

## Troubleshooting Deployment

### Issue: Build fails with "Module not found"

**Solution:** Ensure all dependencies are in `requirements.txt`

Check your requirements.txt contains:
```
streamlit==1.31.0
pandas==2.2.0
python-docx==1.1.0
webvtt-py==0.4.6
spacy==3.7.2
https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.7.1/en_core_web_sm-3.7.1-py3-none-any.whl
```

### Issue: App crashes on startup

**Solution:** Check the logs in Streamlit Cloud dashboard
- Click on your app
- View the "Logs" tab
- Look for error messages

Common fixes:
- Ensure `app.py` is in the root directory
- Check that all imports are correct
- Verify file paths are relative, not absolute

### Issue: spaCy model not loading

**Solution:** The spaCy model is included in requirements.txt and should install automatically. If it fails:

1. Update requirements.txt to use a different installation method:
```
spacy==3.7.2
```

2. Add a `packages.txt` file with:
```
python3-dev
```

3. Create a `setup.sh` file:
```bash
#!/bin/bash
python -m spacy download en_core_web_sm
```

### Issue: App is slow or times out

**Solution:** 
- Streamlit Cloud free tier has resource limits
- Consider optimizing keyword extraction
- Use caching (`@st.cache_resource`) for heavy operations

## Managing Your Deployment

### Viewing Analytics

Streamlit Cloud provides basic analytics:
- Number of visitors
- App uptime
- Resource usage

Access via: Dashboard → Your App → Analytics

### App Settings

You can configure:
- **Custom domain**: Link your own domain (paid feature)
- **Password protection**: Restrict access (paid feature)
- **Resource allocation**: Upgrade for more resources (paid feature)

### Deleting Your App

If you need to remove the app:
1. Go to Streamlit Cloud dashboard
2. Click on your app
3. Click "⋮" menu
4. Select "Delete app"

## Free Tier Limits

Streamlit Cloud free tier includes:
- ✅ Unlimited public apps
- ✅ 1 GB RAM per app
- ✅ 1 CPU core per app
- ✅ Community support
- ❌ No custom domains
- ❌ No password protection
- ❌ Apps sleep after inactivity (wake up automatically when accessed)

## Alternative Deployment Options

If Streamlit Cloud doesn't meet your needs:

### 1. Heroku (Free tier available)
- More control over environment
- Requires more setup
- Good for production apps

### 2. AWS/Azure/GCP
- Full control
- Requires cloud knowledge
- Costs money

### 3. Local Network Deployment
- Run on a company server
- Accessible only within your network
- Requires IT support

## Security Considerations

### Public Deployment
- Your app URL is public (anyone with the link can access)
- Don't include sensitive data in the code
- Don't commit API keys or passwords

### Private Deployment
- Upgrade to Streamlit Cloud paid tier for password protection
- Or deploy on your own infrastructure with authentication

## Best Practices

1. **Version Control**: Always commit changes before deploying
2. **Testing**: Test locally before pushing to GitHub
3. **Documentation**: Keep README.md updated
4. **Monitoring**: Check logs regularly for errors
5. **Updates**: Keep dependencies updated for security

## Getting Help

- **Streamlit Docs**: [docs.streamlit.io](https://docs.streamlit.io)
- **Community Forum**: [discuss.streamlit.io](https://discuss.streamlit.io)
- **GitHub Issues**: Report bugs in your repository

## Next Steps

After deployment:
1. ✅ Test the app with real transcript files
2. ✅ Share the URL with your team
3. ✅ Gather feedback
4. ✅ Make improvements based on usage
5. ✅ Monitor for any issues

---

🎉 Congratulations! Your Transcript Converter is now live and accessible to your team!